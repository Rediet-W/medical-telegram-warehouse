from pydantic import BaseModel

class VisualStats(BaseModel):
    image_category: str
    count: int

class ProductReport(BaseModel):
    product_name: str
    mention_count: int