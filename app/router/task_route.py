from fastapi import APIRouter, Depends
from app.db.database import get_db
from sqlalchemy.orm import Session
from app.email.email_task import send_thank_you_email_task
from app.service.task_service import delete_feedback, get_feedback, create_feedback,get_feedback_by_id
from app.schema.users import FeedbackCreate, FeedbackResponse

router = APIRouter(prefix="/feedback", tags=["FEEDBACK"])


@router.post("/create_feedback", response_model=FeedbackResponse)
def feedback(feedback: FeedbackCreate,db: Session = Depends(get_db)):

    saved_feedback = create_feedback(feedback, db)

    send_thank_you_email_task.delay(recipient_name=feedback.name,recipient_email=feedback.email)

    return saved_feedback 


@router.get("/feedback")
def get_all_feedback(db:Session=Depends(get_db)):
    return get_feedback(db) 


@router.get("/{id}")
def feedback_id(feedback_id:int,db:Session=Depends(get_db)): 

    return get_feedback_by_id(db,feedback_id) 


@router.delete("/{id}")
def feedback_delete(feedback_id:int,db:Session=Depends(get_db)):
    return delete_feedback(db,feedback_id)


