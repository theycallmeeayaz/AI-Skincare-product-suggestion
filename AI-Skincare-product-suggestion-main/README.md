# SkinSense — AI-Powered Skincare Product Recommender

SkinSense analyzes a user's skin through a combination of AI-based facial analysis and a
guided questionnaire, then recommends real, price-ranked skincare products available in India.

## Overview

Choosing the right skincare products is confusing — people often don't know their actual
skin type, what concerns to target, or which products are worth the money. SkinSense solves
this by combining:

- **AI-based skin analysis** using the Face++ computer vision API to detect acne, pigmentation,
  dark circles, and overall skin health from a photo
- **A guided questionnaire** (7 questions) to determine skin type (oily / dry / combination /
  normal / sensitive) — since this isn't something a photo alone reliably reveals
- **A weighted recommendation engine** that ranks products by skin-type fit, concern match,
  rating, and price

## Features

- User authentication (JWT-based signup/login)
- Photo + questionnaire-based skin analysis
- Custom skin-type classification logic (hybrid AI + rule-based scoring)
- Product recommendation engine with a transparent, weighted match score
- Curated database of real Indian skincare products (cleansers, moisturizers, serums, sunscreens)
- Clean, responsive UI built with Next.js and Tailwind CSS

## Tech Stack

**Frontend:** Next.js 15 (React, TypeScript), Tailwind CSS, lucide-react
**Backend:** FastAPI (Python), SQLAlchemy ORM
**Database:** PostgreSQL (production) / SQLite (local development)
**Auth:** JWT (python-jose), bcrypt password hashing (passlib)
**External API:** Face++ (Megvii) for facial skin attribute detection

## How Skin Type Detection Works

Face++'s API returns objective scores for acne, pigmentation ("stain"), dark circles, and
overall skin health — but it does not classify oily/dry/combination skin type directly.
SkinSense fills this gap with a 7-question survey covering midday shine, post-wash feel,
pore visibility, flaking, breakout frequency, product sensitivity, and evening oiliness.
Each answer contributes weighted points toward oily/dry/combination/normal/sensitive
categories, which are then combined with the Face++ acne/health scores for a final
classification. This hybrid approach was a deliberate design choice — it makes the
system's reasoning explainable rather than relying on a single opaque model.

## Recommendation Scoring

Each product is scored against a user's profile using a weighted formula:

- 30% — skin type match
- 30% — concern match (acne, pigmentation, dryness, etc.)
- 25% — product rating
- 15% — price reasonableness

This produces a transparent 0-100 match score shown alongside every recommendation.

## Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+
- A free [Face++ developer account](https://www.faceplusplus.com/) (API key + secret)

### Backend Setup

```bash
cd backend
python3 -m venv venv
source venv/Scripts/activate   # Windows (Git Bash)
# source venv/bin/activate      # Mac/Linux
pip install -r requirements.txt
```

Create a `.env` file in `backend/`:
FACEPP_API_KEY=your_key_here
FACEPP_API_SECRET=your_secret_here
JWT_SECRET_KEY=your_random_secret_here
DATABASE_URL=sqlite:///./skinsense_dev.db

Run the server:
```bash
uvicorn app.main:app --reload --port 8000
```

API docs available at `http://127.0.0.1:8000/docs`.

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Visit `http://localhost:3000`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/signup` | Create a new user account |
| POST | `/auth/login` | Log in and receive a JWT |
| POST | `/analyze/` | Upload photo + questionnaire, get skin analysis (auth required) |
| GET | `/recommendations/{skin_profile_id}` | Get ranked product recommendations |
| GET | `/products/` | Browse/filter products by skin type, category, price |

## Known Limitations

- The product database is manually curated (~35 products) rather than live-scraped, to
  keep the system fast and reliable — pricing/ratings may not reflect real-time changes.
- Face++'s free tier has a limited monthly request quota, suitable for demo/development use.
- Skin analysis accuracy depends on photo lighting and quality; this is disclosed as a
  known constraint of camera-based skin analysis generally, not unique to this project.

## Future Improvements

- Expand the product catalog with a periodic scraping/refresh pipeline
- Add user history so people can track skin changes over time
- Support multiple photos (different lighting/angles) for more robust analysis
- A/B test the recommendation scoring weights against user feedback

## Author

Built by Ayush as a full-stack + applied ML project.
