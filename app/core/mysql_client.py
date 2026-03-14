import os
from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.exc import SQLAlchemyError

# 数据库配置（复用配置，支持环境变量优先级）
DB_CONFIG = {
    'host': os.getenv("MYSQL_HOST", 'localhost'),      # 优先读环境变量
    'port': int(os.getenv("MYSQL_PORT", 3306)),         # 端口转整数
    'user': os.getenv("MYSQL_USER", 'root'),
    'password': os.getenv("MYSQL_PASSWORD", '123456'), # 上线时通过环境变量传密码
    'database': os.getenv("MYSQL_DB", 'lbot'),          # 修正为lbot库
    'charset': 'utf8mb4'
}

# 构造符合SQLAlchemy规范的数据库URL
DATABASE_URL = (
    f"mysql+pymysql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@"
    f"{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}?charset={DB_CONFIG['charset']}"
)

class MysqlClient:
    """SQLAlchemy 数据库连接池封装类（单例模式）"""
    # 类变量：存储连接池（sessionmaker实例）
    _session_factory: sessionmaker = None

    @classmethod
    def _init_db_pool(cls):
        """初始化数据库连接池（懒加载，仅第一次调用时初始化）"""
        if cls._session_factory is None:
            try:
                # 创建引擎（核心连接池配置）
                engine = create_engine(
                    DATABASE_URL,
                    pool_size=10,          # 连接池常驻连接数
                    max_overflow=20,       # 超出pool_size的临时连接数（总连接=pool_size+max_overflow）
                    pool_timeout=20,       # 获取连接的超时时间（秒）
                    pool_recycle=3600,     # 连接自动回收时间（秒，避免长连接失效，正数）
                    echo=False,            # 生产环境关闭SQL日志
                    connect_args={
                        'connect_timeout': 5  # 数据库连接超时时间
                    }
                )
                # 创建会话工厂（绑定引擎）
                cls._session_factory = sessionmaker(
                    bind=engine,
                    autocommit=False,    # 关闭自动提交
                    autoflush=False,     # 关闭自动刷新
                    expire_on_commit=False  # 提交后不失效对象
                )
                print("MySQL连接池初始化成功")
            except SQLAlchemyError as e:
                print(f"MySQL连接池初始化失败：{str(e)}")
                raise  # 抛出异常，避免后续使用空连接池
        return cls._session_factory

    @classmethod
    def get_session(cls) -> Session:
        """
        获取数据库会话（业务层调用入口）
        :return: SQLAlchemy Session实例
        """
        session_factory = cls._init_db_pool()
        return session_factory()

    @classmethod
    def close_session(cls, session: Session):
        """
        关闭会话（释放连接回连接池）
        :param session: 要关闭的Session实例
        """
        if session:
            try:
                session.close()
            except SQLAlchemyError as e:
                print(f"关闭数据库会话失败：{str(e)}")