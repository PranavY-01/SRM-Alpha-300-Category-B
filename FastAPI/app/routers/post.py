from .. import models, schemas
from typing import List
from fastapi import FastAPI, Response, status, HTTPException, Depends, APIRouter

from sqlalchemy.orm import Session
from ..database import get_db

router = APIRouter()

@router.get("/post", response_model=List[schemas.PostResponse]) 
def get_post(db:Session = Depends(get_db)):
    # cursor.execute("""SELECT * FROM post""")
    # post = cursor.fetchall()
    posts = db.query(models.Post).all()
    return posts 

@router.post("/post", status_code=status.HTTP_201_CREATED, response_model=schemas.PostResponse)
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

@router.get("/post/id/{id}", response_model=schemas.PostResponse)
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

@router.get("/post/latest", response_model=schemas.PostResponse)
def get_latest_post(id: int, db: Session = Depends(get_db)):
    # cursor.execute("SELECT * FROM post ORDER BY id DESC LIMIT 1")
    # post = cursor.fetchone()
    # return { "latest_post": post }
    post = db.query(models.Post).order_by(models.Post.id.desc()).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No posts found"
        )
    return post

@router.delete("/post/id/{id}", status_code=status.HTTP_204_NO_CONTENT)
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

@router.put("/post/id/{id}", response_model=schemas.PostResponse)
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
