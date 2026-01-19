from sqlalchemy import Column, Integer, String, Float, Boolean
from ..database.database import Base

class Community(Base):
    __tablename__ = "communities"
    
    id = Column(Integer, primary_key=True, index=True)
    manager_id = Column(Integer, nullable=False)
    name = Column(String, nullable=False)
    location = Column(String, nullable=False)
    description = Column(String)
    pricing = Column(String)
    image_url = Column(String)
    phone = Column(String)
    specialty_label = Column(String)
    rating = Column(Float, default=0.0)
    is_featured = Column(Boolean, default=False)
    is_premium = Column(Boolean, default=False)
    facilities = Column(String)

