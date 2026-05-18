import sys
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy.exc import SQLAlchemyError

from app.db.base import Base
from app.db.session import engine
from app.routers import user
from app.schemas.response import ApiResponse, success_response
from app.utils import build_database_error_message, register_exception_handlers


@asynccontextmanager
async def lifespan(_app: FastAPI):
    try:
        Base.metadata.create_all(bind=engine)
    except SQLAlchemyError as exc:
        message = build_database_error_message(exc)
        print(message, file=sys.stderr)
        raise RuntimeError(message) from exc

    yield


app = FastAPI(
    title="FastAPI SQLAlchemy Demo",
    description="一个使用 FastAPI + SQLAlchemy 的用户管理小项目",
    version="0.1.0",
    lifespan=lifespan,
)

register_exception_handlers(app)


@app.get("/", response_model=ApiResponse[dict[str, str]])
def root():
    return success_response({"message": "FastAPI SQLAlchemy Demo running"})


app.include_router(user.router)
