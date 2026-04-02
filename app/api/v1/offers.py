from fastapi import APIRouter, HTTPException
from app.schemas.offer import OfferCreate

router = APIRouter()


@router.post("/offers")
def submit_offer(req: OfferCreate):
    # later add concurrency checks
    return {"message": "Offer submitted"}
