from uuid import UUID
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.db.models.enquiry import Enquiry
from app.schemas.enquiry import EnquiryCreate
from app.core.permission import require_roles

router = APIRouter(tags=["Enquiries"])


@router.post("/listings/{listing_id}/enquiries")
def create_enquiry(
    listing_id: UUID,
    payload: EnquiryCreate,
    user=Depends(require_roles("BUYER")),
    db: Session = Depends(get_db),
):
    enquiry = Enquiry(
        listing_id=listing_id,
        buyer_id=user.id,
        message=payload.message,
    )
    db.add(enquiry)
    db.commit()
    db.refresh(enquiry)
    return enquiry
