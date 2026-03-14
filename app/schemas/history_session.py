from pydantic import BaseModel
class HistorySession(BaseModel) :
    bot_id : int
    user_id : int
    platform : str
    create_time : str
    comment : str#历史信息 人物画像