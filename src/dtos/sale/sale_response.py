from pydantic import BaseModel
from datetime import datetime

# DTO para responder ventas
class SaleResponseDTO(BaseModel):

    id: int
    folio: str
    location_id: int
    datetime: datetime
    total: float
    status: str
    created_at: datetime
    updated_at: datetime