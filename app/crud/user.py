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
    offset = (page - 1) * page_size
    statement = select(User)
    count_statement = select(func.count()).select_from(User)

    if keyword:
        condition = User.name.contains(keyword)
        statement = statement.where(condition)
        count_statement = count_statement.where(condition)

    statement = statement.offset(offset).limit(page_size)
    users = db.scalars(statement).all()
    total = db.scalar(count_statement) or 0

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
