import requests
from app.config import FACEPP_API_KEY, FACEPP_API_SECRET

# Change this if your console shows api-cn instead of api-us
FACEPP_BASE_URL = "https://api-us.faceplusplus.com"
DETECT_ENDPOINT = f"{FACEPP_BASE_URL}/facepp/v3/detect"


class FaceAnalysisError(Exception):
    pass


def analyze_face_image(image_bytes: bytes) -> dict:
    """
    Sends an image to Face++ Detect API with skinstatus attributes.
    Returns the raw skinstatus dict: {health, stain, acne, dark_circle}
    Raises FaceAnalysisError if no face is detected or the API call fails.
    """
    payload = {
        "api_key": FACEPP_API_KEY,
        "api_secret": FACEPP_API_SECRET,
        "return_attributes": "skinstatus",
    }
    files = {
        "image_file": ("face.jpg", image_bytes, "image/jpeg")
    }

    response = requests.post(DETECT_ENDPOINT, data=payload, files=files, timeout=15)
    result = response.json()

    if response.status_code != 200:
        error_msg = result.get("error_message", "Unknown error from Face++")
        raise FaceAnalysisError(f"Face++ API error: {error_msg}")

    faces = result.get("faces", [])
    if not faces:
        raise FaceAnalysisError("No face detected in the image. Please try a clearer, front-facing photo.")

    skinstatus = faces[0].get("attributes", {}).get("skinstatus", {})
    return {
        "health": skinstatus.get("health"),
        "stain": skinstatus.get("stain"),
        "acne": skinstatus.get("acne"),
        "dark_circle": skinstatus.get("dark_circle"),
        "raw_response": result,
    }