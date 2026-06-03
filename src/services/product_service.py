from fastapi import HTTPException
from starlette import status
from sqlalchemy.orm import Session

from datetime import datetime, timezone

from dtos.product.product_create import ProductCreateDTO
from dtos.product.product_update import ProductUpdateDTO
from models.product import Product
from repositories.product_repository import ProductRepository


class ProductService:

    @staticmethod
    def get_products(db: Session):
        return ProductRepository.get_products(db=db)

    @staticmethod
    def find_product(product_id: int, db: Session):
        product = ProductRepository.find_product(product_id=product_id, db=db)

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Producto no encontrado"
            )

        return product

    @staticmethod
    def create_product(dto: ProductCreateDTO, db: Session):
        now = datetime.now(timezone.utc)

        product = Product(
            barcode=dto.barcode,
            name=dto.name,
            description=dto.description,
            brand=dto.brand,
            price=dto.price,
            stock=dto.stock,
            active=True,
            created_at=now,
            updated_at=now
        )

        return ProductRepository.create_product(data=product, db=db)

    @staticmethod
    def update_product(dto: ProductUpdateDTO, db: Session):
        product = Product(
            id=dto.id,
            barcode=dto.barcode,
            name=dto.name,
            description=dto.description,
            brand=dto.brand,
            price=dto.price,
            stock=dto.stock,
            active=dto.active,
            updated_at=datetime.now(timezone.utc)
        )

        product = ProductRepository.update_product(data=product, db=db)

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Producto no encontrado"
            )

        return product

    @staticmethod
    def delete_product(product_id: int, db: Session):
        product = ProductRepository.delete_product(product_id=product_id, db=db)

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Producto no encontrado"
            )

        return product
