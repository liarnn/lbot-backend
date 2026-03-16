from sqlalchemy import Column, String, Integer, BigInteger, Text, DateTime
from sqlalchemy.sql import func
from app.utils.database import Base

# 4. 切片向量表
class DocumentChunkDB(Base):
    __tablename__ = "document_chunk"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    doc_id = Column(String(64), index=True, nullable=False)
    chunk_index = Column(Integer, nullable=False)
    content = Column(Text, nullable=False)
    vector_id = Column(String(100), nullable=True)
    create_time = Column(DateTime, default=func.now())