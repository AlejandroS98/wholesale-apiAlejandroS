from fastapi import HTTPException
from starlette import status
from sqlalchemy.orm import Session

from datetime import datetime, timezone

from dtos.sale.sale_create import SaleCreateDTO
from dtos.sale.sale_update import SaleUpdateDTO
from models.sale import Sale
from repositories.sale_detail_repository import SaleDetailRepository
from repositories.sale_repository import SaleRepository


class SaleService:

    @staticmethod
    def get_sales(db: Session):
        return SaleRepository.get_sales(db=db)

    @staticmethod
    def find_sale(sale_id: int, db: Session):
        sale = SaleRepository.find_sale(sale_id=sale_id, db=db)

        if not sale:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Venta no encontrada"
            )

        return sale

    @staticmethod
    def get_sale_details(sale_id: int, db: Session):
        SaleService.find_sale(sale_id=sale_id, db=db)
        return SaleDetailRepository.get_sale_details(sale_id=sale_id, db=db)

    @staticmethod
    def create_sale(dto: SaleCreateDTO, db: Session):
        now = datetime.now(timezone.utc)

        sale = Sale(
            folio=f"SALE-{int(now.timestamp())}",
            location_id=dto.location_id,
            datetime=now,
            total=dto.total,
            status=dto.status,
            created_at=now,
            updated_at=now
        )

        return SaleRepository.create_sale(data=sale, db=db)

    @staticmethod
    def update_sale(dto: SaleUpdateDTO, db: Session):
        sale = Sale(
            id=dto.id,
            location_id=dto.location_id,
            total=dto.total,
            status=dto.status,
            updated_at=datetime.now(timezone.utc)
        )

        sale = SaleRepository.update_sale(data=sale, db=db)

        if not sale:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Venta no encontrada"
            )

        return sale

    @staticmethod
    def delete_sale(sale_id: int, db: Session):
        sale = SaleRepository.delete_sale(sale_id=sale_id, db=db)

        if not sale:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Venta no encontrada"
            )

        return sale

    @staticmethod
    def calculate_total(sale_id: int, db: Session):
        sale = SaleRepository.calculate_total(sale_id=sale_id, db=db)

        if not sale:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Venta no encontrada"
            )

        return sale
