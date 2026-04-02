from fastapi import APIRouter
from app.schemas.property import PropertyCreate

router = APIRouter()


@router.post("/properties")
def create_property(req: PropertyCreate):
    return {"message": "Property created"}
