from datetime import datetime, timezone
from app.domain.listing.transitions import ALLOWED_TRANSITIONS


class ListingStateError(Exception):
    pass


def change_listing_state(listing, new_state: str):
    current = listing.status
    allowed = ALLOWED_TRANSITIONS.get(current, set())

    if new_state not in allowed:
        raise ListingStateError(f"Invalid transition from {current} to {new_state}")

    listing.status = new_state
    listing.updated_at = datetime.now(timezone.utc)
