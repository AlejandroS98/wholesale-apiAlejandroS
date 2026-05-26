from pydantic import BaseModel

# DTO para crear ventas
class SaleCreateDTO(BaseModel):

    location_id: int
    total: float
    status: str