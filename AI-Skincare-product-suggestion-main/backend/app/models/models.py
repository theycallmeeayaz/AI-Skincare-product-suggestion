from sqlalchemy import (
    Column, Integer, String, Float, ForeignKey, DateTime, Text, JSON
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    skin_profiles = relationship("SkinProfile", back_populates="user")


class SkinProfile(Base):
    """Stores the result of one skin analysis scan for a user."""
    __tablename__ = "skin_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    skin_type = Column(String(50))          # oily / dry / combination / normal / sensitive
    oiliness_score = Column(Float)
    redness_score = Column(Float)
    texture_score = Column(Float)
    pores_score = Column(Float)
    blemishes_score = Column(Float)
    hydration_score = Column(Float)
    pigmentation_score = Column(Float)

    detected_concerns = Column(JSON)        # e.g. ["acne", "dark_circles", "dryness"]
    raw_api_response = Column(JSON)         # full response from analysis API, for debugging/audit

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="skin_profiles")
    recommendations = relationship("Recommendation", back_populates="skin_profile")


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    brand = Column(String(100))
    category = Column(String(100))          # e.g. moisturizer, cleanser, sunscreen
    suitable_skin_types = Column(JSON)      # e.g. ["oily", "combination"]
    targets_concerns = Column(JSON)         # e.g. ["acne", "oiliness"]
    price_inr = Column(Float)
    rating = Column(Float)                  # e.g. 4.3 out of 5
    num_reviews = Column(Integer, default=0)
    ingredients = Column(Text)
    product_url = Column(String(500))       # link to buy
    image_url = Column(String(500))
    source_site = Column(String(100))       # e.g. Nykaa, Purplle, Amazon
    last_updated = Column(DateTime(timezone=True), server_default=func.now())


class Recommendation(Base):
    """Links a skin profile scan to the products recommended for it, with a match score."""
    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True, index=True)
    skin_profile_id = Column(Integer, ForeignKey("skin_profiles.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    match_score = Column(Float)              # computed score (concern match + rating + price fit)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    skin_profile = relationship("SkinProfile", back_populates="recommendations")
    product = relationship("Product")