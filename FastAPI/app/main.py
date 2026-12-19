from typing import Optional, List
from random import randrange
from fastapi import FastAPI, Response, status, HTTPException, Depends
from fastapi.params import Body
from sqlalchemy.orm import Session
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from . import models, schemas, utils
from .database import engine, get_db

from .routers import post, user

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(post.router)
app.include_router(user.router)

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
    {"id": 1, "title": "First Post", "contents": "This is the first post", "is_published": True},
    {"id": 2, "title": "Second Post", "contents": "This is the second post", "is_published": False}]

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

@app.get("/sqlalchemy")
def test_post(db: Session = Depends(get_db)):
    post = db.query(models.Post).all()
    return { "data": post }
