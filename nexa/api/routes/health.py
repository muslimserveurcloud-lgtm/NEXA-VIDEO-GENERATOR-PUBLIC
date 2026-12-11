from fastapi import APIRouter
router = APIRouter()
@router.get("/")
async def root():
    return {"service": "NEXA VIDEO GENERATOR", "owner": "Muslim Black Hats", "status": "online"}
@router.get("/health")
async def health():
    return {"status": "ok"}
