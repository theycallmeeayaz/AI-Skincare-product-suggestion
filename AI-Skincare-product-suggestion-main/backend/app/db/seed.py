from app.db.database import SessionLocal, engine, Base
from app.models.models import Product

# Make sure tables exist before seeding
Base.metadata.create_all(bind=engine)

sample_products = [
    {
        "name": "Oil Control Face Wash",
        "brand": "Cetaphil",
        "category": "cleanser",
        "suitable_skin_types": ["oily", "combination"],
        "targets_concerns": ["oiliness", "acne"],
        "price_inr": 425.0,
        "rating": 4.3,
        "num_reviews": 2150,
        "ingredients": "Salicylic acid, Zinc PCA",
        "product_url": "https://www.nykaa.com/",
        "image_url": "",
        "source_site": "Nykaa",
    },
    {
        "name": "Hyaluronic Acid Moisturizer",
        "brand": "Minimalist",
        "category": "moisturizer",
        "suitable_skin_types": ["dry", "normal"],
        "targets_concerns": ["dryness", "hydration"],
        "price_inr": 549.0,
        "rating": 4.5,
        "num_reviews": 3400,
        "ingredients": "Hyaluronic acid, Ceramides",
        "product_url": "https://www.purplle.com/",
        "image_url": "",
        "source_site": "Purplle",
    },
    {
        "name": "Niacinamide 10% Serum",
        "brand": "Minimalist",
        "category": "serum",
        "suitable_skin_types": ["oily", "combination", "normal"],
        "targets_concerns": ["acne", "pores", "oiliness"],
        "price_inr": 599.0,
        "rating": 4.4,
        "num_reviews": 5200,
        "ingredients": "Niacinamide, Zinc",
        "product_url": "https://www.nykaa.com/",
        "image_url": "",
        "source_site": "Nykaa",
    },
    {
        "name": "Gentle Hydrating Cleanser",
        "brand": "Cetaphil",
        "category": "cleanser",
        "suitable_skin_types": ["dry", "sensitive", "normal"],
        "targets_concerns": ["dryness", "sensitivity"],
        "price_inr": 399.0,
        "rating": 4.6,
        "num_reviews": 8100,
        "ingredients": "Glycerin, Niacinamide",
        "product_url": "https://www.amazon.in/",
        "image_url": "",
        "source_site": "Amazon",
    },
    {
        "name": "Sunscreen Aqua Gel SPF 50",
        "brand": "Neutrogena",
        "category": "sunscreen",
        "suitable_skin_types": ["oily", "combination", "normal", "dry"],
        "targets_concerns": ["sun_protection"],
        "price_inr": 549.0,
        "rating": 4.2,
        "num_reviews": 4300,
        "ingredients": "Zinc oxide, Titanium dioxide",
        "product_url": "https://www.nykaa.com/",
        "image_url": "",
        "source_site": "Nykaa",
    },
]


def seed():
    db = SessionLocal()
    try:
        existing = db.query(Product).count()
        if existing > 0:
            print(f"Products already exist ({existing} rows). Skipping seed.")
            return
        for p in sample_products:
            db.add(Product(**p))
        db.commit()
        print(f"Seeded {len(sample_products)} products.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()