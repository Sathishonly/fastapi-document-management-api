from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from app.core.config import SECRET_KEY,ALGORITHM
from jose import jwt,JWTError
from sqlalchemy.orm import Session
from app.models.user_model import User
from app.core.database import getdb

OAuth2schema = OAuth2PasswordBearer(tokenUrl="/login")

def getcurrentuser(token: str = Depends(OAuth2schema), db: Session = Depends(getdb)):
    
    try:
        
       decodetoken = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
       
       userid = decodetoken.get("userid")
       
       if not userid:
          raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid Token")
      
       user = db.query(User).filter(User.id == userid).first()
       
       if not user:
           raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User Not Found")
       
       return user
       
    except JWTError:
        
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid Token")