from fastapi import APIRouter
from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from blog import schemas
from blog import models
from blog.database import get_db
  
  
 
def create(request:schemas.Blog , db:Session = Depends(get_db),user_id = 1):
    new_blog = models.Blog(title=request.title,body=request.body,user_id = user_id)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog


def get_all_blogs(db:Session = Depends(get_db)):
    blogs = db.query(models.Blog).all()
    return blogs


def get_blog(id,db:Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    return blog



def destroy(id, db : Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        return None
    db.delete(blog)
    db.commit()
    return {"msg": "Blog deleted successfully"}
    
    
def update(id,request : schemas.Blog,db:Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        return None
    
    blog.title = request.title
    blog.body = request.body
    
    db.commit()
    db.refresh(blog)
    return blog