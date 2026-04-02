from pydantic import BaseModel
from uuid import UUID


class PropertyCreate(BaseModel):
    title: str
    description: str
    address: str
    city: str
    country: str


class PropertyOut(PropertyCreate):
    id: UUID
