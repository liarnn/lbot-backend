from fastapi import APIRouter

from app.utils.Result import Result

prompt_router = APIRouter()
@prompt_router.get("/")
async def prompt():
    return Result.success("尚未实现")