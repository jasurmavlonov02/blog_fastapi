from fastapi import APIRouter
from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from blog import schemas
from blog import models
from blog.database import get_db
from blog.utils import hash_password



def create_user(request:schemas.User,db:Session = Depends(get_db)):
    hashed = hash_password(request.password)
    new_user = models.User(
        username = request.username,
        password = hashed,
        email = request.email
        )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def user_list(db:Session = Depends(get_db)):
    users = db.query(models.User).all()
    return users


def get_user(id , db : Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        return None
    return user

