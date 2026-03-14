import os
from openai import OpenAI
from fastapi import APIRouter

from app.agent.agent import run_agent
from app.schemas.chat_schema import ChatRequest

router = APIRouter()

@router.post("/chat")
async def chat(req : ChatRequest):
    result = run_agent(req.content)
    return {"data": result}


# client = OpenAI(
#     # 若没有配置环境变量，请用百炼API Key将下行替换为：api_key="sk-xxx",
#     api_key=os.getenv("DASHSCOPE_API_KEY"),
#     base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
# )
# completion = client.chat.completions.create(
#     model="qwen3-coder-480b-a35b-instruct",
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant."},
#         {"role": "user", "content": "你是谁？"},
#     ],
#     stream=True
# )
# for chunk in completion:
#     print(chunk.choices[0].delta.content, end="", flush=True)