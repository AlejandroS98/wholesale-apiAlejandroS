from pydantic import BaseModel, ConfigDict

# DTO para detalles de venta
class SaleDetailResponseDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    sale_id: int
    product_id: int
    quantity: int
    unit_price: float
    subtotal: float
