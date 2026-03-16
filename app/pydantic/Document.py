from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional, List


# ====================== 文档 ======================
class DocumentDTO(BaseModel):
    filename: str
    file_path: str
    file_size: Optional[int] = 0
    doc_id: str

class Document(DocumentDTO):
    doc_id: str
    status: int
    create_time: datetime

    model_config = ConfigDict(from_attributes=True)