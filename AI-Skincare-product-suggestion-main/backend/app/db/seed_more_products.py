import urllib.parse
from app.db.database import SessionLocal, engine, Base
from app.models.models import Product

Base.metadata.create_all(bind=engine)

more_products = [
    {"name": "Gentle Skin Cleanser 125ml", "brand": "Cetaphil", "category": "cleanser",
     "suitable_skin_types": ["dry", "sensitive", "normal"], "targets_concerns": ["dryness", "sensitivity"],
     "price_inr": 350.0, "rating": 4.6, "num_reviews": 6200, "ingredients": "Glycerin, Niacinamide",
     "product_url": "https://www.nykaa.com/cetaphil-gentle-skin-cleanser/p/20990", "source_site": "Nykaa"},

    {"name": "Oily Skin Cleanser 125ml", "brand": "Cetaphil", "category": "cleanser",
     "suitable_skin_types": ["oily", "combination"], "targets_concerns": ["oiliness", "acne"],
     "price_inr": 380.0, "rating": 4.4, "num_reviews": 3100, "ingredients": "Zinc PCA, Niacinamide",
     "product_url": "https://www.nykaa.com/cetaphil-oily-skin-cleanser/p/20992", "source_site": "Nykaa"},

    {"name": "Pro Oil Control Foam Face Wash 236ml", "brand": "Cetaphil", "category": "cleanser",
     "suitable_skin_types": ["oily", "combination"], "targets_concerns": ["oiliness", "acne"],
     "price_inr": 650.0, "rating": 4.3, "num_reviews": 1800, "ingredients": "Salicylic acid, Zinc",
     "product_url": "https://www.nykaa.com/cetaphil-pro-oil-control-foam-wash/p/392482", "source_site": "Nykaa"},

    {"name": "Moisturising Cream 250g", "brand": "Cetaphil", "category": "moisturizer",
     "suitable_skin_types": ["dry", "sensitive"], "targets_concerns": ["dryness"],
     "price_inr": 750.0, "rating": 4.6, "num_reviews": 5400, "ingredients": "Petrolatum, Glycerin",
     "product_url": "https://www.nykaa.com/cetaphil-moisturising-cream/p/392484", "source_site": "Nykaa"},

    {"name": "Moisturizing Lotion 500ml", "brand": "Cetaphil", "category": "moisturizer",
     "suitable_skin_types": ["normal", "combination"], "targets_concerns": ["dryness"],
     "price_inr": 900.0, "rating": 4.5, "num_reviews": 2900, "ingredients": "Glycerin, Panthenol",
     "product_url": "https://www.nykaa.com/cetaphil-moisturising-lotion/p/20994", "source_site": "Nykaa"},

    {"name": "10% Niacinamide Face Serum 30ml", "brand": "The Derma Co", "category": "serum",
     "suitable_skin_types": ["oily", "combination"], "targets_concerns": ["acne", "oiliness", "pigmentation"],
     "price_inr": 515.0, "rating": 4.4, "num_reviews": 12000, "ingredients": "Niacinamide 10%, Zinc PCA 2%",
     "product_url": "https://thedermaco.com/product/10-niacinamide-serum-for-acne-marks", "source_site": "The Derma Co"},

    {"name": "Ceramide & Vitamin C Sunscreen SPF 50+ 80g", "brand": "Mamaearth", "category": "sunscreen",
     "suitable_skin_types": ["oily", "dry", "combination", "normal"], "targets_concerns": ["sun_protection", "pigmentation"],
     "price_inr": 699.0, "rating": 4.5, "num_reviews": 8700, "ingredients": "Ceramides, Vitamin C",
     "product_url": "https://mamaearth.in/product/vitamin-c-daily-glow-sunscreen", "source_site": "Mamaearth"},

    {"name": "Hyaluronic Acid 2% Serum", "brand": "Minimalist", "category": "serum",
     "suitable_skin_types": ["dry", "normal"], "targets_concerns": ["dryness", "hydration"],
     "price_inr": 549.0, "rating": 4.4, "num_reviews": 4100, "ingredients": "Hyaluronic acid",
     "product_url": "https://beminimalist.co/products/hyaluronic-acid-2-pga", "source_site": "Minimalist"},

    {"name": "15% Vitamin C Serum", "brand": "Plum", "category": "serum",
     "suitable_skin_types": ["normal", "combination"], "targets_concerns": ["pigmentation", "dullness"],
     "price_inr": 695.0, "rating": 4.3, "num_reviews": 5600, "ingredients": "Vitamin C, Ferulic acid",
     "product_url": "https://plumgoodness.com/products/15-vitamin-c-face-serum-with-mandarins", "source_site": "Plum"},

    {"name": "Oil-Free Acne Wash", "brand": "Neutrogena", "category": "cleanser",
     "suitable_skin_types": ["oily"], "targets_concerns": ["acne", "oiliness"],
     "price_inr": 350.0, "rating": 4.2, "num_reviews": 9800, "ingredients": "Salicylic acid",
     "product_url": "https://www.nykaa.com/neutrogena-oil-free-acne-wash/p/2569", "source_site": "Nykaa"},

    {"name": "Super Light Gel Moisturizer", "brand": "Pond's", "category": "moisturizer",
     "suitable_skin_types": ["oily", "combination"], "targets_concerns": ["oiliness"],
     "price_inr": 199.0, "rating": 4.3, "num_reviews": 15000, "ingredients": "Glycerin, Aloe vera",
     "product_url": "https://www.nykaa.com/ponds-super-light-gel-moisturiser/p/504226", "source_site": "Nykaa"},

    {"name": "Hydrating Light Moisturizer", "brand": "Simple", "category": "moisturizer",
     "suitable_skin_types": ["normal", "sensitive"], "targets_concerns": ["hydration", "sensitivity"],
     "price_inr": 375.0, "rating": 4.4, "num_reviews": 6700, "ingredients": "Glycerin, Vitamin E",
     "product_url": "https://www.nykaa.com/simple-kind-to-skin-hydrating-light-moisturiser/p/390981", "source_site": "Nykaa"},

    {"name": "Glow+ Dewy Sunscreen SPF 50", "brand": "Aqualogica", "category": "sunscreen",
     "suitable_skin_types": ["oily", "dry", "combination", "normal"], "targets_concerns": ["sun_protection"],
     "price_inr": 549.0, "rating": 4.3, "num_reviews": 3400, "ingredients": "Niacinamide, SPF filters",
     "product_url": "https://aqualogica.in/product/glow-dewy-sunscreen", "source_site": "Aqualogica"},

    {"name": "Vitamin C Sunscreen SPF 50", "brand": "Dot & Key", "category": "sunscreen",
     "suitable_skin_types": ["normal", "combination"], "targets_concerns": ["sun_protection", "pigmentation"],
     "price_inr": 595.0, "rating": 4.2, "num_reviews": 2900, "ingredients": "Vitamin C, SPF filters",
     "product_url": "https://www.dotandkey.com/products/vitamin-c-e-super-bright-sunscreen-spf-50", "source_site": "Dot & Key"},

    {"name": "Phytorx UV Sunblock SPF 70 50g", "brand": "Lotus Professional", "category": "sunscreen",
     "suitable_skin_types": ["oily", "dry", "combination", "normal"], "targets_concerns": ["sun_protection"],
     "price_inr": 765.0, "rating": 4.2, "num_reviews": 2100, "ingredients": "Broad spectrum UV filters",
     "product_url": "https://www.nykaa.com/lotus-professional-phytorx-sunblock-mist-spf-50-pa/p/35471", "source_site": "Nykaa"},

    {"name": "Dermospa Bulgarian Rose Glow Face Wash 80g", "brand": "Lotus Herbals", "category": "cleanser",
     "suitable_skin_types": ["normal", "dry"], "targets_concerns": ["dullness"],
     "price_inr": 275.0, "rating": 4.1, "num_reviews": 1900, "ingredients": "Rose extract",
     "product_url": "https://www.nykaa.com/lotus-herbals-dermospa-bulgarian-rose-glow-brightening-face-wash/p/214640", "source_site": "Nykaa"},

    {"name": "Purifying Neem Face Wash", "brand": "Himalaya", "category": "cleanser",
     "suitable_skin_types": ["oily"], "targets_concerns": ["acne", "oiliness"],
     "price_inr": 110.0, "rating": 4.3, "num_reviews": 21000, "ingredients": "Neem, Turmeric",
     "product_url": "https://himalayawellness.in/products/purifying-neem-face-wash", "source_site": "Himalaya"},

    {"name": "Bio Dandelion Moisturizer", "brand": "Biotique", "category": "moisturizer",
     "suitable_skin_types": ["oily", "combination"], "targets_concerns": ["oiliness"],
     "price_inr": 199.0, "rating": 4.0, "num_reviews": 3200, "ingredients": "Dandelion extract",
     "product_url": "https://www.biotique.com/products/morning-nectar-flawless-skin-moisturizer-120ml", "source_site": "Biotique"},

    {"name": "Vitamin C Face Wash", "brand": "WOW Skin Science", "category": "cleanser",
     "suitable_skin_types": ["normal"], "targets_concerns": ["pigmentation", "dullness"],
     "price_inr": 249.0, "rating": 4.2, "num_reviews": 8300, "ingredients": "Vitamin C",
     "product_url": "https://www.buywow.in/products/vitamin-c-face-wash", "source_site": "WOW"},

    {"name": "Hydra-Glow Sunscreen SPF 50", "brand": "Foxtale", "category": "sunscreen",
     "suitable_skin_types": ["oily", "dry", "combination", "normal"], "targets_concerns": ["sun_protection", "hydration"],
     "price_inr": 599.0, "rating": 4.3, "num_reviews": 2600, "ingredients": "Hyaluronic acid, SPF filters",
     "product_url": "https://foxtale.in/products/dewy-sunscreen-spf-50", "source_site": "Foxtale"},

    {"name": "Oil Free Sunscreen SPF 50", "brand": "Re'equil", "category": "sunscreen",
     "suitable_skin_types": ["oily"], "targets_concerns": ["sun_protection", "oiliness"],
     "price_inr": 425.0, "rating": 4.2, "num_reviews": 3700, "ingredients": "Oil-free base, SPF filters",
     "product_url": "https://www.reequil.com/products/oxybenzone-omc-free-sunscreen", "source_site": "Re'equil"},

    {"name": "Retinol Night Cream", "brand": "Derma Essentia", "category": "moisturizer",
     "suitable_skin_types": ["normal", "combination"], "targets_concerns": ["anti_aging", "fine_lines"],
     "price_inr": 899.0, "rating": 4.1, "num_reviews": 1400, "ingredients": "Retinol",
     "product_url": "https://www.dermaessentia.com/products/retinol-night-cream", "source_site": "Derma Essentia"},

    {"name": "Pineapple De-pigmentation Facewash", "brand": "Plix", "category": "cleanser",
     "suitable_skin_types": ["normal", "combination"], "targets_concerns": ["pigmentation"],
     "price_inr": 399.0, "rating": 4.0, "num_reviews": 1100, "ingredients": "Pineapple extract, AHA",
     "product_url": "https://www.plixlife.com/product/pineapple-depigmentation-facewash", "source_site": "Plix"},

    {"name": "Oat Milk Cleanser", "brand": "Deyga Organics", "category": "cleanser",
     "suitable_skin_types": ["dry", "sensitive"], "targets_concerns": ["dryness", "sensitivity"],
     "price_inr": 350.0, "rating": 4.2, "num_reviews": 620, "ingredients": "Oat milk",
     "product_url": "https://deyga.in/products/oat-milk-cleanser", "source_site": "Deyga"},

    {"name": "Aloe Vera Gel", "brand": "Deyga Organics", "category": "moisturizer",
     "suitable_skin_types": ["oily", "dry", "combination", "normal", "sensitive"], "targets_concerns": ["hydration", "sensitivity"],
     "price_inr": 250.0, "rating": 4.3, "num_reviews": 890, "ingredients": "Aloe vera",
     "product_url": "https://deyga.in/products/aloe-vera-gel", "source_site": "Deyga"},

    {"name": "Hydrating and Barrier Protect Cleanser 250ml", "brand": "Venusia", "category": "cleanser",
     "suitable_skin_types": ["dry", "sensitive"], "targets_concerns": ["dryness", "sensitivity"],
     "price_inr": 350.0, "rating": 4.4, "num_reviews": 1600, "ingredients": "Ceramides, Glycerin",
     "product_url": "https://www.nykaa.com/venusia-hydrating-barrier-protect-cleanser/p/1321568", "source_site": "Nykaa"},

    {"name": "Daily Exfoliating Cleanser 178ml", "brand": "Cetaphil", "category": "cleanser",
     "suitable_skin_types": ["normal", "combination"], "targets_concerns": ["texture", "dullness"],
     "price_inr": 550.0, "rating": 4.3, "num_reviews": 2200, "ingredients": "Gentle exfoliants",
     "product_url": "https://www.nykaa.com/cetaphil-daily-exfoliating-cleanser/p/432029", "source_site": "Nykaa"},

    {"name": "Rice + Probiotics Sunscreen", "brand": "Beauty of Joseon", "category": "sunscreen",
     "suitable_skin_types": ["normal", "dry", "combination"], "targets_concerns": ["sun_protection", "dullness"],
     "price_inr": 899.0, "rating": 4.5, "num_reviews": 4900, "ingredients": "Rice extract, Probiotics",
     "product_url": "https://maccaron.in/en/products/beauty-of-joseon_relief-sun-rice-probiotics-spf50-pa-50ml/8061/", "source_site": "Maccaron"},

    {"name": "3-Step Clear Skin Kit Face Wash", "brand": "Mamaearth", "category": "cleanser",
     "suitable_skin_types": ["oily", "combination"], "targets_concerns": ["acne", "oiliness"],
     "price_inr": 349.0, "rating": 4.3, "num_reviews": 5200, "ingredients": "Salicylic acid, Tea tree",
     "product_url": "https://mamaearth.in/product/tea-tree-face-wash-with-neem-for-acne-and-pimples-100-ml", "source_site": "Mamaearth"},
]

def seed_more():
    db = SessionLocal()
    try:
        added = 0
        for p in more_products:
            # Dynamically generate a working image URL based on the product name
            encoded_name = urllib.parse.quote_plus(p["name"])
            p["image_url"] = f"https://placehold.co/400x400/eeeeee/31343c?text={encoded_name}"
            
            existing = db.query(Product).filter(
                Product.name == p["name"], Product.brand == p["brand"]
            ).first()
            if existing:
                continue
            db.add(Product(**p))
            added += 1
        db.commit()
        print(f"Added {added} new products (skipped {len(more_products) - added} duplicates).")
    finally:
        db.close()


if __name__ == "__main__":
    seed_more()