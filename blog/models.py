from sqlalchemy import Column,Integer,String,DateTime,ForeignKey
from blog.database import Base
from datetime import datetime
from sqlalchemy import UniqueConstraint
from sqlalchemy.orm import relationship



class Blog(Base):
    __tablename__ = 'blog'
    
    id = Column(Integer,primary_key=True,index = True)
    title = Column(String,unique=True)
    body = Column(String)
    user_id = Column(Integer,ForeignKey('users.id'))
    owner = relationship("User",back_populates="blogs")
    # created = Column(DateTime,default=datetime.utcnow)
    # updated = Column(DateTime,default=datetime.utcnow,onupdate=datetime.utcnow)
    __table_args__ = (
        UniqueConstraint('title',name='uq_blog_title'),
    )
   
    
    
class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer,primary_key=True,index = True)
    username = Column(String)
    password = Column(String)
    email = Column(String)
    
    blogs = relationship("Blog",back_populates='owner')
    