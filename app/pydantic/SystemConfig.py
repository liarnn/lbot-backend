from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional, List

# ====================== 系统配置 ======================
class SystemConfigDTO(BaseModel):
    username: str
    api_key: Optional[str] = None
    remark: Optional[str] = None


class SystemConfig(SystemConfigDTO):
    id: int
    create_time: datetime
    update_time: datetime
    password: str

    model_config = ConfigDict(from_attributes=True)





