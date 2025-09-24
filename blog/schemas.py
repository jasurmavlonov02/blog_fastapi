from pydantic import BaseModel



class Blog(BaseModel):
    title : str 
    body : str 
    
    class Config:
        from_attributes = True
    



class User(BaseModel):
    username : str
    password : str
    email : str
    
    class Config:
        from_attributes = True
    
    
class ShowUser(BaseModel):
    id : int
    username : str
    email : str
    password : str
    blogs : list[Blog] = []
    
    class Config:
        from_attributes = True
        
        
class ShowBlog(BaseModel):
    id : int
    title : str
    body : str
    owner : ShowUser | None = None
    
    class Config:
        from_attributes = True
        
        
class Login(BaseModel):
    username : str
    password : str
    
    class Config:
        from_attributes = True
    
    
class Token(BaseModel):
    access_token: str
    token_type: str
    
    

class TokenData(BaseModel):
    username: str | None = None
