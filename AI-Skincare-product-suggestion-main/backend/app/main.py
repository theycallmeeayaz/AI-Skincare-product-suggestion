from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db.database import engine, Base
from app.models import models  # noqa: F401  (needed so tables are registered with Base)
from app.routers import products, analyze, recommendations, auth, search_agent
app = FastAPI(title="SkinSense API", version="0.1.0")

app.include_router(products.router)
app.include_router(analyze.router)
app.include_router(recommendations.router)
app.include_router(auth.router)
app.include_router(search_agent.router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten this to your frontend URL before deploying
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"status": "ok", "service": "SkinSense API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}