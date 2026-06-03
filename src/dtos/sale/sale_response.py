from pydantic import BaseModel, ConfigDict
from datetime import datetime

# DTO para responder ventas
class SaleResponseDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    folio: str
    location_id: int
    datetime: datetime
    total: float
    status: str
    created_at: datetime
    updated_at: datetime
