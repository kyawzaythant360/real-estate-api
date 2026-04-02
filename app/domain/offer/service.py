from datetime import datetime, timezone
from sqlalchemy.orm import Session
from app.db.models.offer import Offer

from app.domain.listing.service import change_listing_state
from app.db.models.listing import Listing


def accept_offer(db: Session, offer: Offer):
    rows = (
        db.query(Offer)
        .filter(Offer.id == offer.id, Offer.status == "PENDING")
        .update({Offer.status: "ACCEPTED"})
    )

    if rows == 0:
        raise ValueError("Offer already processed")

    listing = db.query(Listing).filter(Listing.id == offer.listing_id).first()
    change_listing_state(listing, "UNDER_OFFER")

    db.commit()
