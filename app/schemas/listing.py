from pydantic import BaseModel
from uuid import UUID
from decimal import Decimal


class ListingCreate(BaseModel):
    property_id: UUID
    price: Decimal
    currency: str


class ListingOut(ListingCreate):
    id: UUID
    status: str  # draft / active / archived
