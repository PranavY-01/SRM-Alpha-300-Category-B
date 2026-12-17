from typing import Optional
from random import randrange
from fastapi import FastAPI, Response, status, HTTPException
from fastapi.params import Body
from pydantic import BaseModel

import psycopg2
from psycopg2.extras import RealDictCursor

import time

app = FastAPI()

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None

while True:
    try:
        conn = psycopg2.connect(host='localhost', database='fastAPI', user='postgres', password='postgres', cursor_factory=psycopg2.extras.RealDictCursor)
        cursor = conn.cursor()
    except Exception as err:
        print("Database connection failed")
        print("Error: ", err)
        time.sleep(5)  # Wait for 5 seconds before trying again
    else:
        print("Database connection was successful")
        break


myPost = [
    {"title": "title1", "content": "content1", "published": True, "rating": 5, "id": 1},
    {"title": "title2", "content": "content2", "published": True, "rating": 4, "id": 2}
    ]

def findPost(id):
    for p in myPost:
        if p["id"] == id:
            return p

def findIndexPost(id):
    for i, p in enumerate(myPost):
        if p['id'] == id:
            return i

@app.get("/")
def read_root():
    return { "message": "Hello World!" }

@app.get("/post")
def get_post():
    return { "data": myPost }

@app.post("/post", status_code=status.HTTP_201_CREATED)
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

@app.delete("/post/id/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int):
    post = findIndexPost(id)
    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f"post with id: {id} was not found")
    myPost.pop(post)
    return {'message': f'post with id: {id} was deleted'}

@app.put("/post/id/{id}")
def update_post(id: int, updated_post: Post):
    post_index = findIndexPost(id)
    if post_index == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f"post with id: {id} was not found")
    
    updated_post_dict = updated_post.model_dump()
    updated_post_dict['id'] = id
    myPost[post_index] = updated_post_dict
    return { "data": updated_post_dict }

