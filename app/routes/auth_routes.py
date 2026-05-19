from fastapi import APIRouter,Depends,HTTPException,status
from jose import jwt,JWTError
from sqlalchemy.orm import Session
from app.core.database import getdb
from app.core.config import SECRET_KEY,ALGORITHM
from app.schemas.user_schema import usercreate,userresponse
from app.schemas.auth_schema import login
from app.models.user_model import User
from app.dependencies.auth import getcurrentuser
from app.core.security import hash_password,verify_password,createaccesstoken,createrefreshtoken




router = APIRouter()


@router.post("/register",response_model=userresponse)
def register(data : usercreate,db : Session = Depends(getdb)):
    exisitinguser = db.query(User).filter(User.email == data.email).first()
    
    if exisitinguser:
         raise HTTPException(

            status_code=status.HTTP_400_BAD_REQUEST,

            detail="Email already exists"
        )
         
    newuser = User(
       name = data.name,
       email = data.email,
       password = hash_password(data.password),
       isactive = True
    )
    
    db.add(newuser)
    db.commit()
    db.refresh(newuser)
    
    accesstoken = createaccesstoken({"userid" : newuser.id})
    refreshtoken = createrefreshtoken({"userid" : newuser.id})
    
    return {
        "status_code" : status.HTTP_201_CREATED,
        "message" : "User Resigter Successfully",
        "data" : newuser,
        "access_token" : accesstoken,
        "refresh_token" : refreshtoken
    }
    
    
@router.post("/login",response_model=userresponse)
def register(data : login,db : Session = Depends(getdb)):
    user = db.query(User).filter(User.email == data.email).first()
    
    if not user:
         raise HTTPException(

            status_code=status.HTTP_400_BAD_REQUEST,

            detail="Email not exists"
        )
         
    password = verify_password(data.password,user.password)
    
    if not password:
        
         raise HTTPException(

            status_code=status.HTTP_400_BAD_REQUEST,

            detail="Invalid Password"
        )
         
    
    accesstoken = createaccesstoken({"userid" : user.id})
    refreshtoken = createrefreshtoken({"userid" : user.id})
    
    return {
        "status_code" : status.HTTP_200_OK,
        "message" : "LogIn Successfully",
        "data" : user,
        "access_token" : accesstoken,
        "refresh_token" : refreshtoken
    }
    

@router.post("/refreshtoken")
def getcurrentuser(refreshtoken: str, db: Session = Depends(getdb)):
    
    try:
        
       decodetoken = jwt.decode(refreshtoken,SECRET_KEY,algorithms=[ALGORITHM])
       
       userid = decodetoken.get("userid")
       
       if not userid:
          raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid Token")
      
       user = db.query(User).filter(User.id == userid).first()
       
       if not user:
           raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User Not Found")
       
       accesstoken = createaccesstoken({"userid": userid})
       
       return {
           "status_code" : status.HTTP_200_OK,
           "data" : accesstoken
       }
       
    except JWTError as e:
        
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=f"Invalid Refresh Token :{e}")