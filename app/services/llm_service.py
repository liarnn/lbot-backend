import os
from openai import OpenAI
import dashscope
from dashscope import Generation

client = OpenAI(
    api_key=os.getenv("OPEN_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
def call_llm(messages):
    completion = client.chat.completions.create(
        model = "qwen3-coder-480b-a35b-instruct",
        messages = messages,
        stream =False,
    )

    return completion.choices[0].message.content
    """异步流式调用通义千问"""
    # 通义千问流式调用
    # responses = Generation.call(
    #     model=os.getenv("MODEL"),
    #     messages=messages,
    #     stream=True,  # 开启流式
    #     result_format="messages"
    # )
    #
    # # 遍历流式响应，返回每个 chunk 的内容
    # for response in responses:
    #     if response.output.choices and response.output.choices[0].delta.content:
    #         chunk_content = response.output.choices[0].delta.content
    #         yield chunk_content  # 逐个返回内容片段
