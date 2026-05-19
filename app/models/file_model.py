from sqlalchemy import Column,Integer,String,ForeignKey
from app.core.database import Base
from app.models.base_model import Timestamp

class File(Base,Timestamp):
    __tablename__ = "files"
    
    id = Column(Integer,primary_key=True,index=True)
    user_id = Column(Integer,ForeignKey("users.id",ondelete="CASCADE"))
    filename = Column(String,nullable=False)