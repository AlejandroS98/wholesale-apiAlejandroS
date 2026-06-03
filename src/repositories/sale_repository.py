from datetime import datetime, timezone
from sqlalchemy import func
from sqlalchemy.orm import Session
from models.sale import Sale
from models.sale_detail import SaleDetail
from services.location_service import LocationService


class SaleRepository:

    @staticmethod
    def get_sales(db: Session):
        sales = db.query(Sale).all()
        return sales

    @staticmethod
    def find_sale(sale_id: int, db: Session):
        sale = db.query(Sale).filter(Sale.id == sale_id).first()
        return sale

    @staticmethod
    def create_sale(data: Sale, db: Session):
        LocationService.find_location(location_id=data.location_id, db=db)

        db.add(data)
        db.commit()
        db.refresh(data)
        return data

    @staticmethod
    def update_sale(data: Sale, db: Session):
        LocationService.find_location(location_id=data.location_id, db=db)

        sale = SaleRepository.find_sale(sale_id=data.id, db=db)

        if sale is None:
            return None

        sale.location_id = data.location_id
        sale.total = data.total
        sale.status = data.status
        sale.updated_at = data.updated_at

        db.commit()
        db.refresh(sale)
        return sale

    @staticmethod
    def delete_sale(sale_id: int, db: Session):
        sale = SaleRepository.find_sale(sale_id=sale_id, db=db)

        if sale is None:
            return None

        db.delete(sale)
        db.commit()
        return sale

    @staticmethod
    def calculate_total(sale_id: int, db: Session):
        sale = SaleRepository.find_sale(sale_id=sale_id, db=db)

        if sale is None:
            return None

        total = db.query(func.coalesce(func.sum(SaleDetail.subtotal), 0)).filter(
            SaleDetail.sale_id == sale_id
        ).scalar()

        sale.total = total
        sale.updated_at = datetime.now(timezone.utc)
        db.commit()
        db.refresh(sale)
        return sale
