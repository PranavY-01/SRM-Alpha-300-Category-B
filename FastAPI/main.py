from typing import Optional
from random import randrange
from fastapi import FastAPI, Response, status, HTTPException
from fastapi.params import Body
from pydantic import BaseModel

app = FastAPI()

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None

myPost = [
    {"title": "title1", "content": "content1", "published": True, "rating": 5, "id": 1},
    {"title": "title2", "content": "content2", "published": True, "rating": 4, "id": 2}
    ]

def findPost(id):
    for p in myPost:
        if p["id"] == id:
            return p

@app.get("/")
def read_root():
    return { "message": "Hello World!" }

@app.get("/post")
def get_post():
    return { "data": myPost }

@app.post("/post")
def create_post(new_post: Post): 
    
    post_dict = new_post.model_dump()
    post_dict ['id'] = randrange(0, 100000)
    myPost.append(post_dict)
    return { "data": post_dict }

@app.get("/post/id/{id}")
def retrieve_post(id: int):
    post = findPost(int(id))
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f"post with id: {id} was not found")
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return { "message": f"post with id: {id} was not found" }
    return { "post_detail": post }

@app.get("/post/latest")
def get_latest_post():
    post = myPost[len(myPost) - 1]
    return { "latest_post": post }