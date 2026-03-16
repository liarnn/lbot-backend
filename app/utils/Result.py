# app/utils/Result.py
from pydantic import BaseModel
from typing import Any, Optional

class Result(BaseModel):
    code: int = 200
    message: str = ""
    data: Optional[Any] = None
    total: Optional[int] = None

    @staticmethod
    def ok(data: Any = None):
        return Result(code=200, message="success", data=data)
    @staticmethod
    def ok_with_total(data: Any = None, total: int = 0):
        return Result(code=200, message="success", data=data, total=total)

    @staticmethod
    def error(message: str = "操作失败", code: int = 500):
        return Result(code=code, message=message, data=None)