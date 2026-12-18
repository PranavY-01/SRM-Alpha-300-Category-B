from pydantic import BaseModel


class Post(BaseModel):
    title: str
    contents: str
    is_published: bool = True

class CreatePost(BaseModel):
    title: str
    contents: str
    is_published: bool = True

class UpdatePost(BaseModel):
    title: str
    contents: str
    is_published: bool = True