from sqlalchemy import create_engine
from app.core.config import settings
from sqlalchemy.orm import Session, sessionmaker

engine = create_engine(settings.DATABASE_URL)

sessionlocal = sessionmaker(autoflush=False,autocommit=False,bind=engine)

Session = sessionlocal() 

def get_db():

    db = sessionlocal()

    try:
        yield db 

    finally:
        db.close()

