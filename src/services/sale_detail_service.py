from fastapi import HTTPException
from sqlalchemy.orm import Session
from starlette import status

from dtos.sale_detail.sale_detail_create import SaleDetailCreateDTO
from dtos.sale_detail.sale_detail_update import SaleDetailUpdateDTO

from models.product import Product
from models.sale_detail import SaleDetail

from repositories.product_repository import ProductRepository
from repositories.sale_detail_repository import SaleDetailRepository


class SaleDetailService:

    @staticmethod
    def get_sale_details(sale_id: int, db: Session):

        return SaleDetailRepository.get_sale_details(
            sale_id=sale_id,
            db=db
        )

    @staticmethod
    def create_sale_detail(dto: SaleDetailCreateDTO, db: Session):

        product = ProductRepository.find_product(
            product_id=dto.product_id,
            db=db
        )

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Producto no encontrado"
            )

        detail = SaleDetail(
            sale_id=dto.sale_id,
            product_id=dto.product_id,
            quantity=dto.quantity,
            unit_price=product.price,
            subtotal=product.price * dto.quantity
        )

        return SaleDetailRepository.create_sale_detail(
            data=detail,
            db=db
        )

    @staticmethod
    def update_sale_detail(dto: SaleDetailUpdateDTO, db: Session):

        detail = SaleDetailRepository.find_sale_detail(
            detail_id=dto.id,
            db=db
        )

        if not detail:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Detalle no encontrado"
            )

        detail.quantity = dto.quantity
        detail.subtotal = detail.unit_price * dto.quantity

        return SaleDetailRepository.update_sale_detail(
            data=detail,
            db=db
        )

    @staticmethod
    def delete_sale_detail(detail_id: int, db: Session):

        detail = SaleDetailRepository.delete_sale_detail(
            detail_id=detail_id,
            db=db
        )

        if not detail:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Detalle no encontrado"
            )

        return detail