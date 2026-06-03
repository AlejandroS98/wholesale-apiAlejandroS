from sqlalchemy.orm import Session

from models.sale_detail import SaleDetail
from models.sale import Sale
from models.product import Product


class SaleDetailRepository:

    @staticmethod
    def get_sale_details(sale_id: int, db: Session):

        return db.query(SaleDetail).filter(
            SaleDetail.sale_id == sale_id
        ).all()

    @staticmethod
    def find_sale_detail(detail_id: int, db: Session):

        return db.query(SaleDetail).filter(
            SaleDetail.id == detail_id
        ).first()

    @staticmethod
    def create_sale_detail(data: SaleDetail, db: Session):

        sale = db.query(Sale).filter(
            Sale.id == data.sale_id
        ).first()

        if sale is None:
            return None

        product = db.query(Product).filter(
            Product.id == data.product_id
        ).first()

        if product is None:
            return None

        db.add(data)
        db.commit()
        db.refresh(data)

        return data

    @staticmethod
    def update_sale_detail(data: SaleDetail, db: Session):

        detail = SaleDetailRepository.find_sale_detail(
            detail_id=data.id,
            db=db
        )

        if detail is None:
            return None

        detail.quantity = data.quantity
        detail.unit_price = data.unit_price
        detail.subtotal = data.subtotal

        db.commit()
        db.refresh(detail)

        return detail

    @staticmethod
    def delete_sale_detail(detail_id: int, db: Session):

        detail = SaleDetailRepository.find_sale_detail(
            detail_id=detail_id,
            db=db
        )

        if detail is None:
            return None

        db.delete(detail)
        db.commit()

        return detail