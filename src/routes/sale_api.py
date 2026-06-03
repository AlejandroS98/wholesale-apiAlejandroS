from fastapi import APIRouter, Depends
from typing import List
from starlette import status
from sqlalchemy.orm import Session

# Servicios
from services.sale_service import SaleService
from config.database import get_db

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
def get_sales(db: Session = Depends(get_db)):

    return SaleService.get_sales(db=db)


# Obtener venta por ID
@router.get(
    "/{sale_id}",
    response_model=SaleResponseDTO,
    status_code=status.HTTP_200_OK
)
def find_sale(sale_id: int, db: Session = Depends(get_db)):

    return SaleService.find_sale(sale_id=sale_id, db=db)


# Obtener detalles de una venta
@router.get(
    "/{sale_id}/details",
    response_model=List[SaleDetailResponseDTO],
    status_code=status.HTTP_200_OK
)
def get_sale_details(sale_id: int, db: Session = Depends(get_db)):

    return SaleService.get_sale_details(sale_id=sale_id, db=db)


# Crear venta
@router.post(
    "/",
    response_model=SaleResponseDTO,
    status_code=status.HTTP_201_CREATED
)
def create_sale(data: SaleCreateDTO, db: Session = Depends(get_db)):

    return SaleService.create_sale(dto=data, db=db)


# Actualizar venta
@router.put(
    "/",
    response_model=SaleResponseDTO,
    status_code=status.HTTP_202_ACCEPTED
)
def update_sale(data: SaleUpdateDTO, db: Session = Depends(get_db)):

    return SaleService.update_sale(dto=data, db=db)


# Eliminar venta
@router.delete(
    "/{sale_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_sale(sale_id: int, db: Session = Depends(get_db)):

    SaleService.delete_sale(sale_id=sale_id, db=db)


# Recalcular total
@router.post(
    "/{sale_id}/calculate-total",
    response_model=SaleResponseDTO
)
def calculate_total(sale_id: int, db: Session = Depends(get_db)):

    return SaleService.calculate_total(sale_id=sale_id, db=db)
