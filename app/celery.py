from celery import Celery

celery = Celery("feedback_app",broker="redis://localhost:6379/0",include=["app.email.email_task"])