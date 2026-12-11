import httpx
from nexa.config import settings

class AgnesError(RuntimeError):
    pass

class AgnesClient:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base = settings.agnes_api_base_url.rstrip("/")

    def headers(self):
        return {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}

    async def create_text_video(self, prompt: str, seconds: int = 5, size: str = "720P"):
        payload = {"model": settings.default_video_model, "prompt": prompt,
                   "mode": "text", "seconds": seconds, "size": size, "n": 1}
        async with httpx.AsyncClient(timeout=httpx.Timeout(90, connect=20)) as client:
            response = await client.post(f"{self.base}/videos", headers=self.headers(), json=payload)
            if response.is_error:
                raise AgnesError(f"Agnes create failed ({response.status_code}): {response.text[:400]}")
            data = response.json()
        job_id = data.get("video_id") or data.get("id")
        if not job_id:
            raise AgnesError(f"Agnes response did not contain a video id: {str(data)[:300]}")
        return str(job_id)

    async def get_video_status(self, job_id: str):
        async with httpx.AsyncClient(timeout=45) as client:
            response = await client.get(
                "https://apihub.agnes-ai.com/agnesapi",
                params={"video_id": job_id, "model_name": settings.default_video_model},
                headers=self.headers(),
            )
            if response.is_error:
                raise AgnesError(f"Agnes status failed ({response.status_code})")
            return response.json()
