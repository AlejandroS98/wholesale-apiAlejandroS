from datetime import datetime, timezone

from dtos.sale.sale_response import SaleResponseDTO

# Datos simulados de ventas
sales_data = [

    SaleResponseDTO(
        id = 1,
        folio = "SALE-001",
        location_id = 1,
        datetime = datetime.now(timezone.utc),
        total = 25500,
        status = "COMPLETED",
        created_at = datetime.now(timezone.utc),
        updated_at = datetime.now(timezone.utc)
    )
]