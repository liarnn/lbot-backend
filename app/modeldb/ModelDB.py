from sqlalchemy import Column, String, Integer, BigInteger, Text, DateTime
from sqlalchemy.sql import func
from app.utils.database import Base



# 2. 模型配置表
class ModelDB(Base):
    __tablename__ = "model"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    model_name = Column(String(100), nullable=False)
    model_type = Column(String(20), nullable=False)  # llm / embedding
    base_url = Column(String(255), nullable=True)
    api_key = Column(String(255), nullable=True)
    prompt = Column(Text, nullable=True)
    create_time = Column(DateTime, default=func.now())
    update_time = Column(DateTime, default=func.now(), onupdate=func.now())