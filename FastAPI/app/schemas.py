from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr



class Post(BaseModel):
    title: str
    contents: str
    is_published: bool = True

class CreatePost(Post):
    pass

class UpdatePost(Post):
    pass

class PostResponse(BaseModel):
    id: int
    title: str
    contents: str
    is_published: bool

    class Config:
        orm_mode = True

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str