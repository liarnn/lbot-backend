import os
from pathlib import Path
import chromadb
from typing import Optional
# 获取当前文件所在目录的父级（假设你的 services 在 app 目录下，所以向上走两级）
# 或者根据你的 run.py 位置来定
BASE_DIR = Path(__file__).resolve().parent.parent.parent  # 指向 D:/code/LBOT-backend

# 定义数据库存储目录，放在项目根目录下的 /storage/chroma_db
DB_PATH = os.path.join(BASE_DIR, "storage", "chroma_db")
class ChromaClient:
    _client: Optional[chromadb.PersistentClient] = None

    @classmethod
    def get_client(cls):
        # 懒加载：只有在第一次调用时才会创建
        if cls._client is None:
            os.makedirs(DB_PATH, exist_ok=True)
            print("正在初始化 ChromaDB 客户端...")
            cls._client = chromadb.PersistentClient(str(DB_PATH))
        return cls._client