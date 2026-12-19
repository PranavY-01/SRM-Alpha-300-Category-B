from typing import Optional, List
from random import randrange
from fastapi import FastAPI, Response, status, HTTPException, Depends
from fastapi.params import Body

from sqlalchemy.orm import Session

import psycopg2
from psycopg2.extras import RealDictCursor

import time

from . import models, schemas
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()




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

@app.get("/post", response_model=list[schemas.PostResponse])
def get_post(db: Session = Depends(get_db)):
    # cursor.execute("""SELECT * FROM post""")
    # post = cursor.fetchall()
    posts = db.query(models.Post).all()
    return posts 

@app.post("/post", status_code=status.HTTP_201_CREATED, response_model=schemas.PostResponse)
def create_post(new_post: schemas.CreatePost, db: Session = Depends(get_db)): 
    # cursor.execute("""INSERT INTO post (title, contents, is_published) VALUES (%s, %s, %s) RETURNING * """,
    #                (new_post.title, new_post.contents, new_post.is_published))
    # post_created = cursor.fetchone()
    # conn.commit()
    post = models.Post(title=new_post.title, contents=new_post.contents, is_published=new_post.is_published)
    db.add(post)
    db.commit()
    db.refresh(post)
    return post 

@app.get("/post/id/{id}", response_model=schemas.PostResponse)
def retrieve_post(id: int, db: Session = Depends(get_db)):
    # cursor.execute("SELECT * FROM post WHERE id = %s", (id,))
    # call_post = cursor.fetchone()
    # if call_post is None:
    #     raise HTTPException(
    #         status_code=status.HTTP_404_NOT_FOUND,
    #         detail=f"post with id: {id} was not found"
    #     )

    post = db.query(models.Post).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id: {id} was not found"
        )

    return post

@app.get("/post/latest", response_model=schemas.PostResponse)
def get_latest_post():
    cursor.execute("SELECT * FROM post ORDER BY id DESC LIMIT 1")
    post = cursor.fetchone()
    return { "latest_post": post }

@app.delete("/post/id/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id: {id} was not found"
        )
    db.delete(post)
    db.commit()
    return post

@app.get("/post/latest", response_model=schemas.PostResponse)
def get_latest_post():
    cursor.execute("SELECT * FROM post ORDER BY id DESC LIMIT 1")
    post = cursor.fetchone()
    return { "latest_post": post }




@app.put("/post/id/{id}", response_model=schemas.PostResponse)
def update_post(id: int, updated_post: schemas.UpdatePost, db: Session = Depends(get_db)):
    
    # cursor.execute("SELECT * FROM post WHERE id = %s", (id,))
    # call_post = cursor.fetchone()
    # if call_post is None:
    #    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
    #                        detail=f"post with id: {id} was not found")
    
    # updated_post_dict = updated_post.model_dump()
    # updated_post_dict['id'] = id
    # updated_post_dict['is_published'] = updated_post.is_published
    # cursor.execute("UPDATE post SET title = %s, contents = %s, is_published = %s WHERE id = %s", (updated_post_dict['title'], updated_post_dict['contents'], updated_post_dict['is_published'], id))
    # conn.commit()

    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f"post with id: {id} was not found")

    post_query.update(updated_post.model_dump(), synchronize_session=False)
    db.commit()
    db.refresh(post)
    return post

@app.get("/sqlalchemy")
def test_post(db: Session = Depends(get_db)):
    post = db.query(models.Post).all()
    return { "data": post }

# --------------------------------------------------
@app.post("/user", status_code=status.HTTP_201_CREATED, response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = models.User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user