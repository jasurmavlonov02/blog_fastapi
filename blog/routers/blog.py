from fastapi import APIRouter
from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from blog import schemas
from blog import models
from blog.database import get_db
from blog.repository import blog as blog_repo
from blog.routers.auth import get_current_user

router = APIRouter(
    prefix="/blogs",
    tags=["Blogs"]
)
   
        
@router.post('/',status_code=201)
def create(request:schemas.Blog , db:Session = Depends(get_db),current_user = Depends(get_current_user)):
    return blog_repo.create(request,db)


@router.get('/',response_model=list[schemas.ShowBlog])
def get_all_blogs(db:Session = Depends(get_db),current_user = Depends(get_current_user)):
    return blog_repo.get_all_blogs(db)


@router.get('/{id}',response_model=schemas.ShowBlog)
def get_blog(id,db:Session = Depends(get_db),current_user = Depends(get_current_user)):
    blog = blog_repo.get_blog(id,db)
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    return blog




@router.delete('/{id}',status_code=204)
def destroy(id, db : Session = Depends(get_db),current_user = Depends(get_current_user)):
    blog = blog_repo.destroy(id,db)
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    return blog

    
    
@router.put('/{id}',status_code=202)
def update(id,request : schemas.Blog,db:Session = Depends(get_db),current_user = Depends(get_current_user)):
    blog = blog_repo.update(id,request,db)
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    return blog
