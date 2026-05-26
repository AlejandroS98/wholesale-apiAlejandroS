from pydantic import BaseModel

# DTO para crear productos
class ProductCreateDTO(BaseModel):

    barcode: str
    name: str
    description: str
    brand: str
    price: float
    stock: int