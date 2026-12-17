from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.models import SkinProfile, User
from app.services.face_analysis import analyze_face_image, FaceAnalysisError
from app.services.skin_classifier import classify_skin_type
from app.services.auth_dependency import get_current_user

router = APIRouter(prefix="/analyze", tags=["analyze"])


@router.post("/")
async def analyze_skin(
    midday_shine: str = Form(...),
    after_wash_feel: str = Form(...),
    visible_pores: str = Form(...),
    flaking_or_rough_patches: str = Form(...),
    acne_frequency: str = Form(...),
    reacts_to_new_products: str = Form(...),
    oiliness_by_evening: str = Form(...),
    image: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    image_bytes = await image.read()

    try:
        facepp_result = analyze_face_image(image_bytes)
    except FaceAnalysisError as e:
        raise HTTPException(status_code=400, detail=str(e))

    questionnaire = {
        "midday_shine": midday_shine,
        "after_wash_feel": after_wash_feel,
        "visible_pores": visible_pores,
        "flaking_or_rough_patches": flaking_or_rough_patches,
        "acne_frequency": acne_frequency,
        "reacts_to_new_products": reacts_to_new_products,
        "oiliness_by_evening": oiliness_by_evening,
    }

    classification = classify_skin_type(questionnaire, facepp_result)

    profile = SkinProfile(
        user_id=current_user.id,
        skin_type=classification["skin_type"],
        oiliness_score=facepp_result.get("acne"),  # proxy for now, refined later
        redness_score=facepp_result.get("dark_circle"),
        hydration_score=facepp_result.get("health"),
        pigmentation_score=facepp_result.get("stain"),
        blemishes_score=facepp_result.get("acne"),
        detected_concerns=classification["detected_concerns"],
        raw_api_response=facepp_result.get("raw_response"),
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)

    return {
        "skin_profile_id": profile.id,
        "skin_type": profile.skin_type,
        "detected_concerns": profile.detected_concerns,
        "facepp_scores": {
            "health": facepp_result.get("health"),
            "stain": facepp_result.get("stain"),
            "acne": facepp_result.get("acne"),
            "dark_circle": facepp_result.get("dark_circle"),
        },
        "points_breakdown": classification["points_breakdown"],
    }