from sqlalchemy import Column, String, Integer, Text, DateTime
from datetime import datetime
from app.db.base import Base



class User(Base):
    __tablename__="feedback_table"

    id = Column(Integer,primary_key=True)
    name = Column(String)
    email = Column(String,unique=True,index=True)
    subject = Column(String)
    message = Column(Text)
    created_at = Column(DateTime,default=datetime.utcnow) 
