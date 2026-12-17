from typing import List, Dict
from sqlalchemy.orm import Session

from app.models.models import Product


def score_product(product: Product, skin_type: str, concerns: List[str]) -> float:
    """
    Computes a match score (0-100) for a product against a user's skin type and concerns.
    Weighting: 50% concern/skin-type match, 30% rating, 20% price reasonableness.
    """
    score = 0.0

    # 1. Skin type match (up to 30 points)
    suitable_types = product.suitable_skin_types or []
    if skin_type in suitable_types:
        score += 30

    # 2. Concern match (up to 30 points, spread across matched concerns)
    targets = product.targets_concerns or []
    if concerns:
        matched = len(set(concerns) & set(targets))
        score += (matched / len(concerns)) * 30

    # 3. Rating (up to 25 points) - rating is out of 5
    if product.rating:
        score += (product.rating / 5) * 25

    # 4. Price reasonableness (up to 15 points) - cheaper gets more points,
    # using a soft cap at 1500 INR so ultra-cheap items don't dominate unfairly
    if product.price_inr:
        price_score = max(0, 1 - (product.price_inr / 1500)) * 15
        score += price_score

    return round(score, 2)


def get_recommendations_for_profile(
    db: Session, skin_type: str, concerns: List[str], top_n: int = 10
) -> List[Dict]:
    """Returns top N products ranked by match score for a given skin type + concerns."""
    all_products = db.query(Product).all()

    scored = []
    for product in all_products:
        match_score = score_product(product, skin_type, concerns)
        scored.append({"product": product, "match_score": match_score})

    scored.sort(key=lambda x: x["match_score"], reverse=True)
    return scored[:top_n]