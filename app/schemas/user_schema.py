from pydantic import BaseModel,EmailStr,Field,field_validator

class usercreate(BaseModel):
    name : str = Field(...)
    email : EmailStr = Field(...,example="test@gmail.com")
    password : str = Field(...,min_length=6,max_length=12,example="password@123")
    @field_validator("password")
    @classmethod
    def validate_password(cls, value):

        if " " in value:

            raise ValueError(
                "Password should not contain spaces"
            )

        return value
    
class user(BaseModel):
    id : int
    name : str
    email : str
    isactive : bool
    
class userresponse(BaseModel):
    status_code : int
    message: str
    data : user
    access_token : str
    refresh_token : str 
    
    class Config():
        from_attributes = True
        
    