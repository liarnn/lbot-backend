from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional, List
# ====================== 切片 ======================
class DocumentChunkDTO(BaseModel):
    doc_id: str
    chunk_index: int
    content: str
    vector_id: Optional[str] = None

class DocumentChunk(DocumentChunkDTO):
    id: int
    create_time: datetime

    model_config = ConfigDict(from_attributes=True)