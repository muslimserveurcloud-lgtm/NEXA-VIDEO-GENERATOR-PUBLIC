# Architecture

- `nexa/api`: FastAPI health endpoint and Telegram webhook receiver.
- `nexa/bot`: Telegram application, handlers, keyboards, and conversation state.
- `nexa/db`: SQLAlchemy models and asynchronous session management.
- `nexa/repositories`: database access.
- `nexa/security`: encrypted provider secrets and admin/webhook checks.
- `nexa/services`: Agnes API client and persisted video job orchestration.
- `scripts`: deployment and environment utilities.
- `tests`: basic automated tests.

Production reliability requires a persistent database and a dedicated durable worker/queue.
The included in-process job runner is a starter implementation; a production worker should use
Redis + Celery/ARQ or an equivalent queue to survive process restarts and platform sleeping.
