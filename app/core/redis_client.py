import redis
import os
from redis.exceptions import RedisError
from typing import Any, Optional, Dict, List

# 全局连接池（单例）
class RedisClient:
    _pool: Optional[redis.ConnectionPool] = None

    # 初始化连接池（懒加载）
    @classmethod
    def _init_pool(cls):
        if cls._pool is None:
            cls._pool = redis.ConnectionPool(
                host='localhost',
                port=6379,
                # password='123456',  # 上线抽离出来 到环境变量
                db=0,
                decode_responses=True,
                max_connections=30,
                socket_timeout=5,
                socket_keepalive=True
            )
        return cls._pool

    # 获取 Redis 客户端实例
    @classmethod
    def get_client(cls) -> redis.StrictRedis:
        return redis.StrictRedis(connection_pool=cls._init_pool())

    # -------------------------- 业务常用方法封装 --------------------------
    # 字符串操作
    @classmethod
    def set_value(cls, key: str, value: Any, ex: Optional[int] = None) -> bool:
        """设置字符串值，ex为过期时间（秒）"""
        try:
            client = cls.get_client()
            return client.set(key, value, ex=ex)
        except RedisError as e:
            print(f"Redis设置字符串失败：key={key}, error={e}")
            return False

    @classmethod
    def get_value(cls, key: str) -> Optional[str]:
        """获取字符串值"""
        try:
            client = cls.get_client()
            return client.get(key)
        except RedisError as e:
            print(f"Redis获取字符串失败：key={key}, error={e}")
            return None

    # 哈希操作
    @classmethod
    def hset_value(cls, key: str, mapping: Dict[str, Any]) -> bool:
        """设置哈希值"""
        try:
            client = cls.get_client()
            client.hset(key, mapping=mapping)
            return True
        except RedisError as e:
            print(f"Redis设置哈希失败：key={key}, error={e}")
            return False

    @classmethod
    def hget_all(cls, key: str) -> Dict[str, str]:
        """获取哈希所有字段"""
        try:
            client = cls.get_client()
            return client.hgetall(key)
        except RedisError as e:
            print(f"Redis获取哈希失败：key={key}, error={e}")
            return {}

    # 通用操作
    @classmethod
    def delete_key(cls, key: str) -> bool:
        """删除key"""
        try:
            client = cls.get_client()
            return client.delete(key) > 0
        except RedisError as e:
            print(f"Redis删除key失败：key={key}, error={e}")
            return False

    @classmethod
    def expire_key(cls, key: str, ex: int) -> bool:
        """设置key过期时间"""
        try:
            client = cls.get_client()
            return client.expire(key, ex)
        except RedisError as e:
            print(f"Redis设置过期时间失败：key={key}, error={e}")
            return False