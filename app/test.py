from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.mysql_client import MysqlClient
from app.core.redis_client import RedisClient
def test_mysql_operation():
    """测试数据库操作（模拟业务层调用）"""
    session = None
    try:
        # 1. 获取会话
        session = MysqlClient.get_session()
        client = RedisClient.get_client()
        client.setex("ad",10,"py")
        print(client.get("ad"))
        client.close()
        # 2. 执行SQL（示例：查询用户表）
        # 方式1：原生SQL
        result = session.execute(text("select 2"))
        print("数据库连接测试成功，返回结果：", result.scalar())

        # 方式2：ORM操作（假设已有User模型）
        # from models import User
        # user = session.query(User).filter(User.id == 1).first()
        # print(f"查询到用户：{user.name}")

        # 3. 提交事务（增删改操作必须提交）
        # session.add(User(name="张三", age=25))
        # session.commit()

    except SQLAlchemyError as e:
        # 4. 异常时回滚事务
        if session:
            session.rollback()
        print(f"数据库操作失败：{str(e)}")
    finally:
        # 5. 最终关闭会话（释放连接）
        MysqlClient.close_session(session)


if __name__ == "__main__":
    test_mysql_operation()