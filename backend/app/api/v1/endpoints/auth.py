from fastapi import APIRouter

from app.schemas.auth import LoginRequest, LoginResponse, UserInfo
from app.schemas.common import ApiResponse

router = APIRouter()


@router.post("/login", response_model=ApiResponse[LoginResponse])
def login(payload: LoginRequest) -> ApiResponse[LoginResponse]:
    user = UserInfo(id=1, username=payload.username, real_name="系统管理员")
    return ApiResponse.success(
        LoginResponse(
            access_token="demo-access-token",
            refresh_token="demo-refresh-token",
            user=user,
        )
    )


@router.get("/me", response_model=ApiResponse[UserInfo])
def me() -> ApiResponse[UserInfo]:
    return ApiResponse.success(UserInfo(id=1, username="admin", real_name="系统管理员"))
