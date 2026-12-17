from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.models import SkinProfile, Recommendation
from app.services.recommendation_engine import get_recommendations_for_profile

router = APIRouter(prefix="/recommendations", tags=["recommendations"])


@router.get("/{skin_profile_id}")
def get_recommendations(skin_profile_id: int, top_n: int = 10, db: Session = Depends(get_db)):
    profile = db.query(SkinProfile).filter(SkinProfile.id == skin_profile_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Skin profile not found")

    ranked = get_recommendations_for_profile(
        db, skin_type=profile.skin_type, concerns=profile.detected_concerns or [], top_n=top_n
    )

    results = []
    for entry in ranked:
        product = entry["product"]
        match_score = entry["match_score"]

        # Save this recommendation to the DB for record-keeping
        rec = Recommendation(
            skin_profile_id=profile.id,
            product_id=product.id,
            match_score=match_score,
        )
        db.add(rec)

        results.append({
            "product_id": product.id,
            "name": product.name,
            "brand": product.brand,
            "category": product.category,
            "price_inr": product.price_inr,
            "rating": product.rating,
            "num_reviews": product.num_reviews,
            "product_url": product.product_url,
            "match_score": match_score,
        })

    db.commit()

    return {
        "skin_profile_id": profile.id,
        "skin_type": profile.skin_type,
        "detected_concerns": profile.detected_concerns,
        "recommendations": results,
    }