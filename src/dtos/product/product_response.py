from pydantic import BaseModel, ConfigDict
from datetime import datetime

# DTO para responder productos
class ProductResponseDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    barcode: str
    name: str
    description: str
    brand: str
    price: float
    stock: int
    active: bool
    created_at: datetime
    updated_at: datetime
