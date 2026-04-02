from sqlalchemy.orm import Session
from app.db.models.listing import Listing
from app.db.models.property import Property


def search_listings(
    db: Session,
    city: str | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    limit=20,
    offset=0,
):
    query = (
        db.query(Listing)
        .join(Property, Listing.property_id == Property.id)
        .filter(
            Listing.status == "ACTIVE",
            Property.is_archived == False,
        )
    )

    if city:
        query = query.filter(Property.city.ilike(f"%{city}%"))

    if min_price is not None:
        query = query.filter(Listing.price >= min_price)

    if max_price is not None:
        query = query.filter(Listing.price <= max_price)

    return query.offset(offset).limit(limit)
