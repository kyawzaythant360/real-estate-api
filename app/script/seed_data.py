from app.db.session import SessionLocal
from app.db.models.user import User
from app.db.models.property import Property
from app.db.models.listing import Listing
from app.core.security import hash_password


def seed():
    db = SessionLocal()

    buyer = User(
        email="buyer@test.com",
        password_hash=hash_password("password"),
        role="BUYER",
    )

    agent = User(
        email="agent@test.com",
        password_hash=hash_password("password"),
        role="AGENT",
    )

    property1 = Property(
        title="Modern Condo",
        description="City center condo",
        address="Downtown",
        city="Yangon",
        country="Myanmar",
        is_verified=True,
    )

    db.add_all([buyer, agent, property1])
    db.flush()

    listing1 = Listing(
        property_id=property1.id,
        price=150000,
        currency="USD",
        status="ACTIVE",
    )

    db.add(listing1)
    db.commit()
    db.close()

    print("✅ Seed data created")


if __name__ == "__main__":
    seed()
