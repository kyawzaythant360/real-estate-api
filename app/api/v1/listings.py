from fastapi import APIRouter, Depends
from app.schemas.listing import ListingCreate
from uuid import UUID
from app.schemas.enquiry import EnquiryCreate as Enquiry
from app.core.dependencies import get_db
from app.core.permission import require_roles
from sqlalchemy.orm import Session

router = APIRouter()


@router.post("/listings")
def create_listing(req: ListingCreate):
    return {"message": "Listing created"}
