from sqlalchemy import Column, String, Integer, BigInteger, Text,  DateTime
from sqlalchemy.sql import func
from app.utils.database import Base

# 3. 文档表
class DocumentDB(Base):
    __tablename__ = "document"

    doc_id = Column(String(64), primary_key=True, index=True)
    filename = Column(String(255), nullable=False)
    file_path = Column(String(255), nullable=False)
    file_size = Column(BigInteger, default=0)
    status = Column(TinyInt, default=1)
    create_time = Column(DateTime, default=func.now())