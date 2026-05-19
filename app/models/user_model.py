from sqlalchemy import Column,String,Integer,Boolean
from app.core.database import Base
from app.models.base_model import Timestamp

class User(Base,Timestamp):
    __tablename__ = "users"
    
    id = Column(Integer,primary_key=True,index=True)
    name = Column(String,nullable=False,index=True)
    email = Column(String,nullable=False,index=True)
    password = Column(String, nullable=False)
    isactive = Column(Boolean,default=True)