from pydantic import BaseModel
from typing import List, Optional


class ProductBase(BaseModel):
    name: str
    brand: Optional[str] = None
    category: Optional[str] = None
    suitable_skin_types: Optional[List[str]] = []
    targets_concerns: Optional[List[str]] = []
    price_inr: Optional[float] = None
    rating: Optional[float] = None
    num_reviews: Optional[int] = 0
    ingredients: Optional[str] = None
    product_url: Optional[str] = None
    image_url: Optional[str] = None
    source_site: Optional[str] = None


class ProductCreate(ProductBase):
    pass


class ProductOut(ProductBase):
    id: int

    class Config:
        from_attributes = True