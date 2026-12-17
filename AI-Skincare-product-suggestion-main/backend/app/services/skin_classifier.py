from typing import Dict, List


def classify_skin_type(questionnaire: dict, facepp_scores: dict) -> Dict:
    """
    Combines questionnaire answers (manual test) with Face++ scores (AI)
    to produce a final skin type and list of detected concerns.

    questionnaire: dict matching QuestionnaireInput fields
    facepp_scores: dict with health, stain, acne, dark_circle (0-100 scale)
    """
    # Points system: each answer nudges toward a skin type
    points = {"oily": 0, "dry": 0, "combination": 0, "normal": 0, "sensitive": 0}

    # 1. Midday shine
    shine = questionnaire.get("midday_shine")
    if shine == "yes_all_over":
        points["oily"] += 2
    elif shine == "yes_tzone_only":
        points["combination"] += 2
    elif shine == "no":
        points["dry"] += 1
        points["normal"] += 1

    # 2. After-wash feel
    after_wash = questionnaire.get("after_wash_feel")
    if after_wash == "tight_dry":
        points["dry"] += 2
    elif after_wash == "comfortable":
        points["normal"] += 2
    elif after_wash == "still_oily":
        points["oily"] += 2

    # 3. Visible pores
    pores = questionnaire.get("visible_pores")
    if pores == "yes_large":
        points["oily"] += 1
        points["combination"] += 1
    elif pores == "some":
        points["combination"] += 1
    elif pores in ("barely", "no"):
        points["dry"] += 1
        points["normal"] += 1

    # 4. Flaking or rough patches
    flaking = questionnaire.get("flaking_or_rough_patches")
    if flaking == "yes_often":
        points["dry"] += 2
    elif flaking == "sometimes":
        points["dry"] += 1
        points["combination"] += 1
    elif flaking in ("rarely", "never"):
        points["normal"] += 1
        points["oily"] += 1

    # 5. Acne frequency (questionnaire self-report)
    acne_freq = questionnaire.get("acne_frequency")
    if acne_freq == "frequent":
        points["oily"] += 2
    elif acne_freq == "occasional":
        points["combination"] += 1

    # 6. Reacts to new products -> sensitivity signal
    reacts = questionnaire.get("reacts_to_new_products")
    if reacts == "yes_often":
        points["sensitive"] += 3
    elif reacts == "sometimes":
        points["sensitive"] += 1

    # 7. Oiliness by evening
    evening = questionnaire.get("oiliness_by_evening")
    if evening == "very_oily":
        points["oily"] += 2
    elif evening == "slightly_oily":
        points["combination"] += 1
    elif evening == "normal":
        points["normal"] += 1
    elif evening == "dry":
        points["dry"] += 2

    # Blend in Face++ AI signal: high acne score reinforces oily/combination
    acne_score = facepp_scores.get("acne") or 0
    if acne_score > 40:
        points["oily"] += 1
    elif acne_score > 20:
        points["combination"] += 1

    # Low "health" score can indicate irritation-prone / sensitive skin
    health_score = facepp_scores.get("health")
    if health_score is not None and health_score < 40:
        points["sensitive"] += 1

    # Final skin type = highest scoring category
    # Special case: if oily and dry are close and both notably higher than others -> combination
    skin_type = max(points, key=points.get)
    if points["oily"] > 0 and points["dry"] > 0 and abs(points["oily"] - points["dry"]) <= 1:
        if points["oily"] >= 3 and points["dry"] >= 3:
            skin_type = "combination"

    # Detected concerns from Face++ scores (thresholds are a reasonable starting point,
    # you can tune these later based on real test results)
    concerns: List[str] = []
    if (facepp_scores.get("acne") or 0) > 25:
        concerns.append("acne")
    if (facepp_scores.get("dark_circle") or 0) > 30:
        concerns.append("dark_circles")
    if (facepp_scores.get("stain") or 0) > 25:
        concerns.append("pigmentation")
    if (facepp_scores.get("health") or 100) < 50:
        concerns.append("overall_skin_health")
    if skin_type == "dry":
        concerns.append("dryness")
    if skin_type == "oily":
        concerns.append("oiliness")
    if skin_type == "sensitive":
        concerns.append("sensitivity")

    return {
        "skin_type": skin_type,
        "detected_concerns": concerns,
        "points_breakdown": points,  # useful for debugging/demoing in interviews
    }