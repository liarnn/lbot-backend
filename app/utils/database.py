from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL= "mysql+pymysql://root:123456@localhost:3306/lbot"
# 创建引擎
engine = create_engine(
    DATABASE_URL,
    pool_size=10,
    max_overflow=20,
    pool_timeout=20,
    pool_recycle=3600,
    echo=False,
    connect_args={
        "connect_timeout": 5
    }
)
# 创建session工厂
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
)
# ORM基类
Base = declarative_base()