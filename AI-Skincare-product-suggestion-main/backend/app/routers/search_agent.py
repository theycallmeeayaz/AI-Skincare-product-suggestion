from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.models import SkinProfile
from app.services.search_agent import get_live_recommendations, SearchAgentError

router = APIRouter(prefix="/search-agent", tags=["search-agent"])


@router.get("/{skin_profile_id}")
def live_search_recommendations(
    skin_profile_id: int,
    category: str = Query("", description="Optional category hint, e.g. 'sunscreen', 'serum', 'cleanser'"),
    top_n: int = 10,
    db: Session = Depends(get_db),
):
    profile = db.query(SkinProfile).filter(SkinProfile.id == skin_profile_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Skin profile not found")

    try:
        results = get_live_recommendations(
            skin_type=profile.skin_type,
            concerns=profile.detected_concerns or [],
            category_hint=category,
            top_n=top_n,
        )
    except SearchAgentError as e:
        raise HTTPException(status_code=502, detail=f"Search agent failed: {str(e)}")

    return {
        "skin_profile_id": profile.id,
        "skin_type": profile.skin_type,
        "detected_concerns": profile.detected_concerns,
        "category_searched": category or "general skincare",
        "live_recommendations": results,
    }