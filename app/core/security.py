from jose import jwt,JWTError
from passlib.context import CryptContext
from app.core.config import (
    SECRET_KEY,
    ALGORITHM,
    ACCESS_TOKEN_EXPIRE_MINUTES,
    REFRESH_TOKEN_EXPIRE_DAYS
)
from datetime import datetime,timedelta

pwdcontent = CryptContext(schemes=['argon2'],deprecated = "auto")

def hash_password(password: str):
    return pwdcontent.hash(password)

def verify_password(plainpassword:str, hashedpassword: str):
    return pwdcontent.verify(plainpassword , hashedpassword)

def createaccesstoken(data : dict):
    
    orgdata = data.copy()
    
    expire = datetime.now() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    orgdata.update({
        "exp" : expire
    })
    
    accesstoken = jwt.encode(orgdata,SECRET_KEY,algorithm=ALGORITHM)
    
    return accesstoken


def createrefreshtoken(data : dict):
    
    orgdata = data.copy()
    
    expire = datetime.now() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    
    orgdata.update({
        "exp" : expire
    })
    
    refreshtoken = jwt.encode(orgdata,SECRET_KEY,algorithm=ALGORITHM)
    
    return refreshtoken