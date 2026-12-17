from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from app.db.database import get_db
from app.models.models import Product
from app.schemas.product import ProductOut

router = APIRouter(prefix="/products", tags=["products"])


@router.get("/", response_model=List[ProductOut])
def list_products(
    skin_type: Optional[str] = None,
    category: Optional[str] = None,
    max_price: Optional[float] = None,
    sort_by: Optional[str] = "rating",  # rating | price_low | price_high
    db: Session = Depends(get_db),
):
    query = db.query(Product)

    if category:
        query = query.filter(Product.category == category)
    if max_price is not None:
        query = query.filter(Product.price_inr <= max_price)

    products = query.all()

    # skin_type filtering happens in Python since it's stored as JSON list
    if skin_type:
        products = [p for p in products if p.suitable_skin_types and skin_type in p.suitable_skin_types]

    if sort_by == "price_low":
        products.sort(key=lambda p: (p.price_inr or 0))
    elif sort_by == "price_high":
        products.sort(key=lambda p: (p.price_inr or 0), reverse=True)
    else:
        products.sort(key=lambda p: (p.rating or 0), reverse=True)

    return products


@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product