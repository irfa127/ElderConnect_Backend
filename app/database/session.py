from sqlalchemy.orm import sessionmaker
from .database import engine ,Base

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

