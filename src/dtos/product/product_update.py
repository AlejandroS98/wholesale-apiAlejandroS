from pydantic import BaseModel

# DTO para actualizar productos
class ProductUpdateDTO(BaseModel):

    id: int
    barcode: str
    name: str
    description: str
    brand: str
    price: float
    stock: int
    active: bool