from fastapi import APIRouter,Depends,HTTPException,status
from blog import schemas
from sqlalchemy.orm import Session
from blog.database import get_db
from blog import models
from blog import utils
from datetime import datetime, timedelta, timezone
from blog.tokens import ACCESS_TOKEN_EXPIRE_MINUTES , create_access_token
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt , JWTError
from blog.tokens import SECRET_KEY, ALGORITHM

router = APIRouter(
    tags=["Authentication"]
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")



@router.post('/login')
def login(request : OAuth2PasswordRequestForm = Depends() ,db:Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == request.username ).first()
    if not user or not utils.verify_password(request.password,user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    access_token_expires = timedelta(minutes=int(ACCESS_TOKEN_EXPIRE_MINUTES))
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token":access_token,"token_type":"bearer"}
    
    


def get_current_user(token : str = Depends(oauth2_scheme),db:Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str | None = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = schemas.TokenData(username=username)
    except JWTError:
        raise credentials_exception
    
    user = db.query(models.User).filter(models.User.username == token_data.username ).first()
      
    if user is None:
        raise credentials_exception
    
    return user