import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware #跨域中间件
from app.api.chat import  router

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(router)

@app.get("/")

async def root():
    return {"message": "Hello lbot"}
