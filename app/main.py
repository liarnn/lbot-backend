import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware #跨域中间件

from app.api.chat import ragchat_router
from app.api.model_api import model_router
from app.api.prompt_api import prompt_router


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(ragchat_router, prefix="/ragchat")
app.include_router(model_router, prefix="/models")
app.include_router(prompt_router, prefix="/prompts")

@app.get("/")

async def root():
    return {"message": "Hello lbot"}
