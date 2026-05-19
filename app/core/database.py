from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from app.core.config import DATABASE_URL

Engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=Engine,autoflush=False)

Base = declarative_base()

def getdb():
   db = SessionLocal()
   try:
       yield db
   finally:
       db.close()

