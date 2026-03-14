from app.agent.prompt import SYSTEM_PROMPT
from app.services.llm_service import call_llm

def run_agent(message):
    message = [
        {"role" : "system", "content" : SYSTEM_PROMPT},
        {"role" : "user", "content" : message}
    ]
    #通过调用message_history提供的接口 将历史会话传给llm


    result = call_llm(message)
    return result