from app.models.users import User
from fastapi import Depends
from app.schema.users import FeedbackCreate
from sqlalchemy.orm import Session 



def create_feedback(feedback=FeedbackCreate,db=Session):

    new_feedback = User(
        name = feedback.name,
        email = feedback.email,
        subject = feedback.subject,
        message = feedback.message

    ) 

    db.add(new_feedback)
    db.commit()
    db.refresh(new_feedback) 

    return new_feedback 



def get_feedback(db:Session):
    feedback = db.query(User).all()

    return feedback 

def get_feedback_by_id(db:Session,feedback_id:int):

    feedback = db.query(User).filter(User.id==feedback_id).first()

    return feedback 


def delete_feedback(db:Session,feedback_id:int):

    existing_feedback = db.query(User).filter(User.id==feedback_id).first()

    if not existing_feedback:
        return None 


    db.delete(existing_feedback)

    db.commit()

    return {"message":"feedback deleted successfully"}