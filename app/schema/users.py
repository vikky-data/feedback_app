from pydantic import BaseModel, EmailStr
from datetime import datetime


class FeedbackCreate(BaseModel):
    name : str 
    email : EmailStr
    subject : str 
    message : str 



class FeedbackResponse(BaseModel):
    id : int 
    name : str 
    subject : str 
    message  : str 
    created_at : datetime

    class Config:
        from_attribute = True 