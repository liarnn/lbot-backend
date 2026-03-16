# app/chat.py 千问大模型版（嵌入+对话全用千问）
import chromadb
import os
from fastapi import APIRouter

from app.pydantic.ChatRequest import ChatRequest
from app.pydantic.Model import Model, ModelDTO
from app.services.ragchat_service import call_ragllm

ragchat_router = APIRouter()


@ragchat_router.post("")
async def chat(messages :ChatRequest,model:ModelDTO):
    return call_ragllm( model,messages)
