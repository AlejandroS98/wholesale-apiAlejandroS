from pydantic import BaseModel

# DTO para actualizar ventas
class SaleUpdateDTO(BaseModel):

    id: int
    location_id: int
    total: float
    status: str