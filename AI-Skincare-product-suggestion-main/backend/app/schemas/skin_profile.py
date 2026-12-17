from pydantic import BaseModel
from typing import List, Optional


class QuestionnaireInput(BaseModel):
    # Each field: pick the option that best matches
    midday_shine: str        # "yes_all_over" | "yes_tzone_only" | "no" | "not_sure"
    after_wash_feel: str      # "tight_dry" | "comfortable" | "still_oily"
    visible_pores: str        # "yes_large" | "some" | "barely" | "no"
    flaking_or_rough_patches: str   # "yes_often" | "sometimes" | "rarely" | "never"
    acne_frequency: str       # "frequent" | "occasional" | "rare" | "never"
    reacts_to_new_products: str     # "yes_often" | "sometimes" | "rarely" | "never"
    oiliness_by_evening: str  # "very_oily" | "slightly_oily" | "normal" | "dry"


class AnalyzeRequest(BaseModel):
    questionnaire: QuestionnaireInput


class SkinProfileOut(BaseModel):
    skin_type: str
    detected_concerns: List[str]
    oiliness_score: Optional[float] = None
    redness_score: Optional[float] = None
    hydration_score: Optional[float] = None
    pigmentation_score: Optional[float] = None
    blemishes_score: Optional[float] = None

    class Config:
        from_attributes = True