from fastapi import APIRouter, Depends
from typing import List
from starlette import status
from sqlalchemy.orm import Session

# Servicios
from services.product_service import ProductService
from config.database import get_db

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
def get_products(db: Session = Depends(get_db)):

    return ProductService.get_products(db=db)


# Obtener producto por ID
@router.get(
    "/{product_id}",
    response_model=ProductResponseDTO,
    status_code=status.HTTP_200_OK
)
def find_product(product_id: int, db: Session = Depends(get_db)):

    return ProductService.find_product(product_id=product_id, db=db)


# Crear producto
@router.post(
    "/",
    response_model=ProductResponseDTO,
    status_code=status.HTTP_201_CREATED
)
def create_product(data: ProductCreateDTO, db: Session = Depends(get_db)):

    return ProductService.create_product(dto=data, db=db)


# Actualizar producto
@router.put(
    "/",
    response_model=ProductResponseDTO,
    status_code=status.HTTP_202_ACCEPTED
)
def update_product(data: ProductUpdateDTO, db: Session = Depends(get_db)):

    return ProductService.update_product(dto=data, db=db)


# Eliminar producto
@router.delete(
    "/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_product(product_id: int, db: Session = Depends(get_db)):

    ProductService.delete_product(product_id=product_id, db=db)
