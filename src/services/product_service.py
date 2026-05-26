from fastapi import HTTPException
from starlette import status

from datetime import datetime, timezone

# Datos simulados
from simulations.products_data import products_data

# DTOs
from dtos.product.product_create import ProductCreateDTO
from dtos.product.product_update import ProductUpdateDTO
from dtos.product.product_response import ProductResponseDTO


class ProductService:


    # Obtener todos los productos
    @staticmethod
    def get_products():

        return products_data


    # Buscar producto por ID
    @staticmethod
    def find_product(product_id: int):

        product = next(
            (p for p in products_data if p.id == product_id),
            None
        )

        if not product:

            raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail = "Producto no encontrado"
            )

        return product


    # Crear producto
    @staticmethod
    def create_product(dto: ProductCreateDTO):

        new_id = max((p.id for p in products_data), default=0) + 1

        now = datetime.now(timezone.utc)

        product = ProductResponseDTO(
            id = new_id,
            barcode = dto.barcode,
            name = dto.name,
            description = dto.description,
            brand = dto.brand,
            price = dto.price,
            stock = dto.stock,
            active = True,
            created_at = now,
            updated_at = now
        )

        products_data.append(product)

        return product


    # Actualizar producto
    @staticmethod
    def update_product(dto: ProductUpdateDTO):

        product = ProductService.find_product(dto.id)

        product.barcode = dto.barcode
        product.name = dto.name
        product.description = dto.description
        product.brand = dto.brand
        product.price = dto.price
        product.stock = dto.stock
        product.active = dto.active
        product.updated_at = datetime.now(timezone.utc)

        return product


    # Eliminar producto (borrado lógico)
    @staticmethod
    def delete_product(product_id: int):

        product = ProductService.find_product(product_id)

        product.active = False
        product.updated_at = datetime.now(timezone.utc)

        return product