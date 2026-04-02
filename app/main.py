from fastapi import FastAPI
from app.api.v1 import auth, properties, listings, offers, search

app = FastAPI(title="Real Estate API")

app.include_router(auth.router, prefix="/api/v1/auth", tags=["Auth"])
app.include_router(properties.router, prefix="/api/v1", tags=["Properties"])
app.include_router(listings.router, prefix="/api/v1", tags=["Listings"])
app.include_router(offers.router, prefix="/api/v1", tags=["Offers"])
app.include_router(search.router, prefix="/api/v1", tags=["Search"])
