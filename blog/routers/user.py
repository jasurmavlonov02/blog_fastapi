from fastapi import APIRouter
from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from blog import schemas
from blog import models
from blog.database import get_db
from blog.repository import user as user_repo
from blog.routers.auth import get_current_user



router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post('/',response_model=schemas.ShowUser)
def create_user(request:schemas.User,db:Session = Depends(get_db),current_user = Depends(get_current_user)):
    return user_repo.create_user(request,db)



@router.get('/',response_model = list[schemas.ShowUser])
def user_list(db:Session = Depends(get_db),current_user = Depends(get_current_user)):
    return user_repo.user_list(db)



@router.get('/{id}',response_model=schemas.ShowUser)
def get_user(id , db : Session = Depends(get_db),current_user = Depends(get_current_user)):
    user = user_repo.get_user(id,db)
    if not user:
        raise HTTPException(status_code=404, detail="Blog not found")
    return user
        

