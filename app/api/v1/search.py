from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.domain.search.quires import search_listings

router = APIRouter()


@router.get("/search/listings")
def search(
    city: str | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    limit: int = 20,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    results = search_listings(db, city, min_price, max_price, limit, offset)
    return results.all()
