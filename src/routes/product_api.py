from fastapi import APIRouter
from typing import List
from starlette import status

# Servicios
from services.product_service import ProductService

# DTOs
from dtos.product.product_create import ProductCreateDTO
from dtos.product.product_update import ProductUpdateDTO
from dtos.product.product_response import ProductResponseDTO


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


# Obtener todos los productos
@router.get(
    "/",
    response_model=List[ProductResponseDTO],
    status_code=status.HTTP_200_OK
)
def get_products():

    return ProductService.get_products()


# Obtener producto por ID
@router.get(
    "/{product_id}",
    response_model=ProductResponseDTO,
    status_code=status.HTTP_200_OK
)
def find_product(product_id: int):

    return ProductService.find_product(product_id)


# Crear producto
@router.post(
    "/",
    response_model=ProductResponseDTO,
    status_code=status.HTTP_201_CREATED
)
def create_product(data: ProductCreateDTO):

    return ProductService.create_product(data)


# Actualizar producto
@router.put(
    "/",
    response_model=ProductResponseDTO,
    status_code=status.HTTP_202_ACCEPTED
)
def update_product(data: ProductUpdateDTO):

    return ProductService.update_product(data)


# Eliminar producto
@router.delete(
    "/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_product(product_id: int):

    ProductService.delete_product(product_id)