from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate


def create_user(db: Session, user_create: UserCreate) -> User:
    user = User(
        name=user_create.name,
        age=user_create.age,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def get_users(
    db: Session,
    page: int,
    page_size: int,
    keyword: str | None = None,
) -> tuple[list[User], int]:
    # 计算要跳过多少条数据
    # page=1 时 offset=0
    # page=2 时 offset=page_size
    page = max(page, 1)
    page_size = max(page_size, 1)
    offset = (page - 1) * page_size

    # 查询用户列表
    statement = select(User)

    # 查询用户总数
    count_statement = select(func.count()).select_from(User)

    # 如果传了搜索关键词
    if keyword:
        # User.name LIKE '%keyword%'
        condition = User.name.contains(keyword)

        # 用户列表加搜索条件
        statement = statement.where(condition)

        # 总数查询也加同样的搜索条件
        count_statement = count_statement.where(condition)

    # 给用户列表加分页
    statement = statement.offset(offset).limit(page_size)

    # 执行列表查询
    users = db.scalars(statement).all()

    # 执行总数查询
    total = db.scalar(count_statement) or 0

    # 返回：当前页用户列表，总条数
    return list(users), total


def get_user(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)


def get_user_by_name(db: Session, name: str) -> User | None:
    statement = select(User).where(User.name == name)
    return db.scalars(statement).first()


def update_user(db: Session, user_id: int, user_update: UserUpdate) -> User | None:
    user = db.get(User, user_id)

    if user is None:
        return None

    user.name = user_update.name
    user.age = user_update.age

    db.commit()
    db.refresh(user)

    return user


def delete_user(db: Session, user_id: int) -> bool:
    user = db.get(User, user_id)

    if user is None:
        return False

    db.delete(user)
    db.commit()

    return True
