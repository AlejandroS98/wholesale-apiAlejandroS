from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from config.database import get_db

from services.sale_detail_service import SaleDetailService

from dtos.sale_detail.sale_detail_create import SaleDetailCreateDTO
from dtos.sale_detail.sale_detail_update import SaleDetailUpdateDTO
from dtos.sale_detail.sale_detail_response import SaleDetailResponseDTO


router = APIRouter(
    prefix="/sale-details",
    tags=["Sale Details"]
)


@router.get("/{sale_id}")
def get_sale_details(
    sale_id: int,
    db: Session = Depends(get_db)
):

    return SaleDetailService.get_sale_details(
        sale_id=sale_id,
        db=db
    )


@router.post("/")
def create_sale_detail(
    data: SaleDetailCreateDTO,
    db: Session = Depends(get_db)
):

    return SaleDetailService.create_sale_detail(
        dto=data,
        db=db
    )


@router.put("/")
def update_sale_detail(
    data: SaleDetailUpdateDTO,
    db: Session = Depends(get_db)
):

    return SaleDetailService.update_sale_detail(
        dto=data,
        db=db
    )


@router.delete("/{detail_id}")
def delete_sale_detail(
    detail_id: int,
    db: Session = Depends(get_db)
):

    return SaleDetailService.delete_sale_detail(
        detail_id=detail_id,
        db=db
    )