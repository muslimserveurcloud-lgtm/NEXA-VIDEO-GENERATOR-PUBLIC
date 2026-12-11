import asyncio
import logging
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from nexa.db.models import VideoJob, User
from nexa.repositories.providers import get_active_agnes_key
from nexa.services.agnes import AgnesClient, AgnesError

log = logging.getLogger(__name__)

async def create_job(session: AsyncSession, telegram_id: int, prompt: str):
    user = await session.get(User, telegram_id)
    if user is None or user.is_banned or user.credits < 1:
        raise ValueError("Insufficient credits or account unavailable")
    user.credits -= 1
    job = VideoJob(telegram_id=telegram_id, prompt=prompt,
                   model="agnes-video-2.5-flash", status="queued")
    session.add(job)
    await session.commit()
    await session.refresh(job)
    return job

async def run_job(job_id: int, session_factory, bot):
    async with session_factory() as session:
        job = await session.get(VideoJob, job_id)
        if not job:
            return
        key = await get_active_agnes_key(session)
        if not key:
            await refund(session, job)
            job.status = "failed"
            job.error_message = "No active Agnes key"
            await session.commit()
            await bot.send_message(job.telegram_id, "Le moteur Agnes n'est pas configuré.")
            return
        try:
            client = AgnesClient(key)
            provider_id = await client.create_text_video(job.prompt)
            job.provider_job_id = provider_id
            job.status = "processing"
            await session.commit()
            for _ in range(60):
                await asyncio.sleep(10)
                status_data = await client.get_video_status(provider_id)
                status = str(status_data.get("status", "")).lower()
                if status in {"completed", "success", "succeeded", "done"}:
                    url = status_data.get("url") or status_data.get("video_url")
                    if not url:
                        raise AgnesError("Completed job has no video URL")
                    job.status, job.result_url = "completed", url
                    await session.commit()
                    await bot.send_video(job.telegram_id, url, caption="Ta vidéo NEXA est prête.")
                    return
                if status in {"failed", "error", "cancelled"}:
                    raise AgnesError(str(status_data)[:400])
            raise AgnesError("Video generation timed out")
        except Exception as exc:
            log.exception("Video job %s failed", job_id)
            await refund(session, job)
            job.status, job.error_message = "failed", str(exc)[:1000]
            await session.commit()
            await bot.send_message(job.telegram_id, "La génération a échoué. Ton crédit a été restitué.")

async def refund(session, job):
    user = await session.get(User, job.telegram_id)
    if user:
        user.credits += 1
