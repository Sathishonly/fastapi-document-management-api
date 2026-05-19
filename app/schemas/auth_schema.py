from pydantic import BaseModel,EmailStr,Field,field_validator

class login(BaseModel):
    email : EmailStr = Field(...,example="example@gmail.com")
    password : str = Field(..., min_length=6,
        example="Password123")
    

class User(BaseModel):
    id : int
    name : str
    email : str
    isactive : bool
    
class loginResponse(BaseModel):
    status_code : int
    message : str
    data : User
    access_token : str
    refresh_token : str 
    
    class Config():
        from_attributes = True
     