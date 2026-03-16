from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional, List
# ====================== 模型配置 ======================
class ModelDTO(BaseModel):
    model_name: str
    model_type: str  # llm / embedding
    base_url: Optional[str] = None
    api_key: Optional[str] = None
    prompt: Optional[str] = None

class Model(ModelDTO):
    id: int
    create_time: datetime
    update_time: datetime

    model_config = ConfigDict(from_attributes=True)