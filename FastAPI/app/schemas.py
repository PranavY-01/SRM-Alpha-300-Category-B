from pydantic import BaseModel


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
