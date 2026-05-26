from datetime import datetime, timezone
from dtos.product.product_response import ProductResponseDTO

# Lista simulada de productos
products_data = [

    ProductResponseDTO(
        id = 1,
        barcode = "750123456",
        name = "Laptop",
        description = "Laptop Gamer",
        brand = "ASUS",
        price = 25000,
        stock = 5,
        active = True,
        created_at = datetime.now(timezone.utc),
        updated_at = datetime.now(timezone.utc)
    ),

    ProductResponseDTO(
        id = 2,
        barcode = "750987654",
        name = "Mouse",
        description = "Mouse RGB",
        brand = "Logitech",
        price = 500,
        stock = 10,
        active = True,
        created_at = datetime.now(timezone.utc),
        updated_at = datetime.now(timezone.utc)
    )
]