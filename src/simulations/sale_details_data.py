from dtos.sale_detail.sale_detail_response import SaleDetailResponseDTO

# Productos dentro de ventas
sale_details_data = [

    SaleDetailResponseDTO(
        id = 1,
        sale_id = 1,
        product_id = 1,
        quantity = 1,
        unit_price = 25000,
        subtotal = 25000
    ),

    SaleDetailResponseDTO(
        id = 2,
        sale_id = 1,
        product_id = 2,
        quantity = 1,
        unit_price = 500,
        subtotal = 500
    )
]