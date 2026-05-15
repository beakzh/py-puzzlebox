from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.crud import user as user_crud
from app.db.session import get_db
from app.schemas.response import ApiResponse, api_response, success_response
from app.schemas.user import UserCreate, UserDelete, UserOut, UserPageOut, UserUpdate


router = APIRouter(
    prefix="/users",
    tags=["users"],
)


@router.post("/", response_model=ApiResponse[None])
def create_user(
    user_create: UserCreate,
    db: Session = Depends(get_db),
):
    existing_user = user_crud.get_user_by_name(db, user_create.name)
    if existing_user is not None:
        return api_response(None, error_code=1, msg="该用户已存在")

    user_crud.create_user(db, user_create)
    return success_response(None, msg="添加成功")


@router.get("/", response_model=ApiResponse[UserPageOut])
def get_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    keyword: str | None = Query(None),
    db: Session = Depends(get_db),
):
    normalized_keyword = keyword.strip() if keyword else None
    users, total = user_crud.get_users(db, page, page_size, normalized_keyword)

    return success_response(
        UserPageOut(items=users, total=total, page=page, page_size=page_size)
    )


@router.get("/detail", response_model=ApiResponse[UserOut])
def get_user(
    user_id: int = Query(..., alias="id"),
    db: Session = Depends(get_db),
):
    user = user_crud.get_user(db, user_id)

    if user is None:
        raise HTTPException(status_code=404, detail="用户不存在")

    return success_response(user)


@router.put("/", response_model=ApiResponse[None])
def update_user(
    user_update: UserUpdate,
    db: Session = Depends(get_db),
):
    existing_user = user_crud.get_user_by_name(db, user_update.name)
    if existing_user is not None and existing_user.id != user_update.id:
        return api_response(None, error_code=1, msg="该用户已存在")

    user = user_crud.update_user(db, user_update.id, user_update)

    if user is None:
        raise HTTPException(status_code=404, detail="用户不存在")

    return success_response(None, msg="修改成功")


@router.delete("/", response_model=ApiResponse[None])
def delete_user(
    user_delete: UserDelete,
    db: Session = Depends(get_db),
):
    success = user_crud.delete_user(db, user_delete.id)

    if not success:
        raise HTTPException(status_code=404, detail="用户不存在")

    return success_response(None, msg="删除成功")
