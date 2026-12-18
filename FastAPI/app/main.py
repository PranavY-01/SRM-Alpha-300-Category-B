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
    contents: str
    is_published: bool = True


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
    {}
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
    cursor.execute("""SELECT * FROM post""")
    post = cursor.fetchall()
    print(post)
    return { "data": post }

@app.post("/post", status_code=status.HTTP_201_CREATED)
def create_post(new_post: Post): 
    cursor.execute("""INSERT INTO post (title, contents, is_published) VALUES (%s, %s, %s) RETURNING * """,
                   (new_post.title, new_post.contents, new_post.is_published))
    post_created = cursor.fetchone()
    conn.commit()
    return { "data": post_created }

@app.get("/post/id/{id}")
def retrieve_post(id: int):
    cursor.execute("SELECT * FROM post WHERE id = %s", (id,))
    post = cursor.fetchone()

    if post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id: {id} was not found"
        )

    return {"post_detail": post}

@app.get("/post/latest")
def get_latest_post():
    cursor.execute("SELECT * FROM post ORDER BY id DESC LIMIT 1")
    post = cursor.fetchone()
    return { "latest_post": post }

@app.delete("/post/id/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int):
    cursor.execute("DELETE FROM post WHERE id = %s RETURNING *", (id,))
    deleted_post = cursor.fetchone()
    if deleted_post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f"post with id: {id} was not found")
    
    conn.commit()


@app.put("/post/id/{id}")
def update_post(id: int, updated_post: Post):
    cursor.execute("SELECT * FROM post WHERE id = %s", (id,))
    call_post = cursor.fetchone()
    if call_post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f"post with id: {id} was not found")
    
    updated_post_dict = updated_post.model_dump()
    updated_post_dict['id'] = id
    updated_post_dict['is_published'] = updated_post.is_published
    cursor.execute("UPDATE post SET title = %s, contents = %s, is_published = %s WHERE id = %s", (updated_post_dict['title'], updated_post_dict['contents'], updated_post_dict['is_published'], id))
    conn.commit()
    # myPost[post_index] = updated_post_dict 
    return { "data": updated_post_dict }

