from app.db.database import SessionLocal, engine, Base
from app.models.models import User

Base.metadata.create_all(bind=engine)


def seed_test_user():
    db = SessionLocal()
    try:
        existing = db.query(User).filter(User.email == "test@skinsense.dev").first()
        if existing:
            print(f"Test user already exists with id={existing.id}")
            return
        user = User(
            name="Test User",
            email="test@skinsense.dev",
            hashed_password="placeholder",  # real hashing comes when we build auth
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        print(f"Created test user with id={user.id}")
    finally:
        db.close()


if __name__ == "__main__":
    seed_test_user()