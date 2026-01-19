from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from enum import Enum

class InquiryStatus(str, Enum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    REJECTED = "rejected"

class InquiryBase(BaseModel):
    community_id: int
    resident_name: str
    resident_age: Optional[int] = None
    applicant_name: str
    applicant_phone: str
    applicant_email: EmailStr
    relation: Optional[str] = None
    move_in_date: Optional[str] = None
    medical_needs: Optional[str] = None
    special_requests: Optional[str] = None

class InquiryCreate(InquiryBase):
    patient_id: int

class InquiryUpdate(BaseModel): #InquiryUpdate
    status: InquiryStatus


class CommunityLink(BaseModel):
    name: str
    image_url: Optional[str] = None
    phone: Optional[str] = None 
    
class InquiryResponse(InquiryBase): #community-details.html
    id: int
    patient_id: int
    status: InquiryStatus
    created_at: datetime
    community: Optional[CommunityLink] = None # Maps to 'community' relationship
    
    class Config:
        from_attributes = True


