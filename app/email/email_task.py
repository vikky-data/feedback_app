from app.celery import celery
import asyncio
from app.email.email_service import send_thank_you_mail


@celery.task(name="app.email.email_task.send_thank_you_email_task")
def send_thank_you_email_task(recipient_name, recipient_email):

    asyncio.run(send_thank_you_mail(recipient_name,recipient_email))  


