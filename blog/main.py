from fastapi import FastAPI,Depends,HTTPException
from blog import schemas,models
from blog.models import Base
from blog.database import engine,SessionLocal
from sqlalchemy.orm import Session
from blog.utils import hash_password
from blog.routers import blog,user,auth


app = FastAPI()


Base.metadata.create_all(engine)


app.include_router(blog.router)
app.include_router(user.router)
app.include_router(auth.router)



@app.get("/")
def root():
    return {"msg": "Welcome to FastAPI project 🚀"}
