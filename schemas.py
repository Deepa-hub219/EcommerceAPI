from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    product_name: str = Field(..., min_length=2)
    description: str
    price: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)


class ProductResponse(ProductCreate):
    id: int

    class Config:
        from_attributes = True