from fastapi import APIRouter
from typing import List
from starlette import status

# Servicios
from services.sale_service import SaleService

# DTOs
from dtos.sale.sale_create import SaleCreateDTO
from dtos.sale.sale_update import SaleUpdateDTO
from dtos.sale.sale_response import SaleResponseDTO

from dtos.sale_detail.sale_detail_response import SaleDetailResponseDTO


router = APIRouter(
    prefix="/sales",
    tags=["Sales"]
)


# Obtener todas las ventas
@router.get(
    "/",
    response_model=List[SaleResponseDTO],
    status_code=status.HTTP_200_OK
)
def get_sales():

    return SaleService.get_sales()


# Obtener venta por ID
@router.get(
    "/{sale_id}",
    response_model=SaleResponseDTO,
    status_code=status.HTTP_200_OK
)
def find_sale(sale_id: int):

    return SaleService.find_sale(sale_id)


# Obtener detalles de una venta
@router.get(
    "/{sale_id}/details",
    response_model=List[SaleDetailResponseDTO],
    status_code=status.HTTP_200_OK
)
def get_sale_details(sale_id: int):

    return SaleService.get_sale_details(sale_id)


# Crear venta
@router.post(
    "/",
    response_model=SaleResponseDTO,
    status_code=status.HTTP_201_CREATED
)
def create_sale(data: SaleCreateDTO):

    return SaleService.create_sale(data)


# Actualizar venta
@router.put(
    "/",
    response_model=SaleResponseDTO,
    status_code=status.HTTP_202_ACCEPTED
)
def update_sale(data: SaleUpdateDTO):

    return SaleService.update_sale(data)


# Eliminar venta
@router.delete(
    "/{sale_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_sale(sale_id: int):

    SaleService.delete_sale(sale_id)


# Recalcular total
@router.post(
    "/{sale_id}/calculate-total",
    response_model=SaleResponseDTO
)
def calculate_total(sale_id: int):

    return SaleService.calculate_total(sale_id)