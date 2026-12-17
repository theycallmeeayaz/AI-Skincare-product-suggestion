import os
from dotenv import load_dotenv

load_dotenv()  # reads the .env file into environment variables

FACEPP_API_KEY = os.getenv("FACEPP_API_KEY")
FACEPP_API_SECRET = os.getenv("FACEPP_API_SECRET")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./skinsense_dev.db")
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")

if not FACEPP_API_KEY or not FACEPP_API_SECRET:
    print("WARNING: Face++ API credentials not found in .env — skin analysis calls will fail.")

if not JWT_SECRET_KEY:
    print("WARNING: JWT_SECRET_KEY not found in .env — authentication will fail.")

if not SERPER_API_KEY:
    print("WARNING: SERPER_API_KEY not found in .env — search agent will fail.")