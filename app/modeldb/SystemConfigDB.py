from sqlalchemy import Column, String, Integer, BigInteger, Text,  DateTime
from sqlalchemy.sql import func
from app.utils.database import Base

# 1. 系统配置表
class SystemConfigDB(Base):
    __tablename__ = "system_config"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), nullable=False)
    password = Column(String(100), nullable=False)
    api_key = Column(String(100), nullable=False)
    remark = Column(String(255), nullable=True)
    create_time = Column(DateTime, default=func.now())
    update_time = Column(DateTime, default=func.now(), onupdate=func.now())