from pydantic import BaseModel


class LoginRequest(BaseModel):
    username: str
    password: str


class UserInfo(BaseModel):
    id: int
    username: str
    real_name: str


class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    user: UserInfo
