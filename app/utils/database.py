from sqlalchemy.exc import SQLAlchemyError

from app.db.session import get_safe_database_url


def build_database_error_message(exc: SQLAlchemyError) -> str:
    return (
        "\n数据库连接失败，应用启动中止。\n"
        f"当前 DATABASE_URL: {get_safe_database_url()}\n"
        "请检查：\n"
        "1. MySQL 服务是否已经启动。\n"
        "2. DATABASE_URL 里的用户名、密码、主机和端口是否正确。\n"
        "3. 数据库 py_puzzlebox 是否已经创建。\n"
        "4. 如果使用 Docker，请确认 MySQL 容器正在运行并映射了 3306 端口。\n"
        "建库示例：CREATE DATABASE py_puzzlebox DEFAULT CHARACTER SET utf8mb4;\n"
        f"底层错误：{exc}\n"
    )
