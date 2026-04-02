from pydantic import BaseModel
from uuid import UUID
from decimal import Decimal
from datetime import datetime


class OfferCreate(BaseModel):
    listing_id: UUID
    amount: Decimal


class OfferOut(BaseModel):
    id: UUID
    amount: Decimal
    status: str  # pending / accepted / rejected
    updated_at: datetime
