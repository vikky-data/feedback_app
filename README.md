# Feedback App API

A FastAPI-based feedback management system that allows users to submit feedback, stores it in a database, and automatically sends thank-you emails asynchronously using Celery and Redis. The project is built with a production-style backend architecture using API routing, database services, background task processing, configuration management, and structured logging.  

# Features
-Create and store user feedback
-Retrieve all feedback records
-Retrieve feedback by ID
-Delete feedback records
-Email confirmation after feedback submission
-Asynchronous email processing using Celery
-Redis message broker integration
-SQLAlchemy ORM database management
-Pydantic request validation
-Environment-based configuration
-API request monitoring middleware 

# Tech Stack
# Backend
-FastAPI
-SQLAlchemy
-Pydantic
-Celery
-Redis
-Postgre Database
-SQLAlchemy-supported relational database

# Email
-FastAPI-Mail
-SMTP

# Development Tools
-Python
-Virtual Environment
-Environment Variables (.env)

# API Endpoints
Create Feedback
POST/feedback/create_feedback 

Get All Feedback
GET/feedback/feedback


Get Feedback By ID
GET/feedback/{feedback_id}

Delete Feedback
DELETE/feedback/{feedback_id} 

# How to run the app
1. Clone the repository
git clone <repository-url>

Move into the project:

cd Feedback_app

2. Create Virtual Environment
python -m venv venv

Activate it:

Windows:

venv\Scripts\activate

Linux/Mac:

source venv/bin/activate

3. Install Dependencies
pip install -r requirements.txt
Environment Variables


Start FastAPI:

uvicorn app.main:app --reload

The API will be available at:

http://127.0.0.1:8000
Running Celery Worker

Make sure Redis is running.

Start Celery:

celery -A app.celery.celery worker --loglevel=info