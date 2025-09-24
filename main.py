from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional


app = FastAPI()

@app.get('/blog')
def index(limit = 10,published : bool = True):
    if published:
        return {'data':f'{limit} published blogs from the db'}
    else:
        return {'data':f'{limit} blogs from the db'}
    
    


@app.get('/blog/{blog_id}/')
def get_blog(blog_id:int):
    return {"data":blog_id}



@app.get('/blog/about/')
def show():
    return {"data":"about blog"}



class Blog(BaseModel):
    title : str
    body : str
    published : Optional[bool] = True 
    
@app.post('/blog')
def create_blog(blog:Blog):
    return {'data':f"Blog is created with title as {blog.title}"}
