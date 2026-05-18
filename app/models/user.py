from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


# 2. 定义 User 模型，对应数据库里的 users 表
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    age: Mapped[int]
