from fastapi import HTTPException
from starlette import status

from datetime import datetime, timezone

# Datos simulados
from simulations.sales_data import sales_data
from simulations.sale_details_data import sale_details_data

# DTOs
from dtos.sale.sale_create import SaleCreateDTO
from dtos.sale.sale_update import SaleUpdateDTO
from dtos.sale.sale_response import SaleResponseDTO

from dtos.sale_detail.sale_detail_response import SaleDetailResponseDTO


class SaleService:


    # Obtener todas las ventas
    @staticmethod
    def get_sales():

        return sales_data


    # Buscar venta por ID
    @staticmethod
    def find_sale(sale_id: int):

        sale = next(
            (s for s in sales_data if s.id == sale_id),
            None
        )

        if not sale:

            raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail = "Venta no encontrada"
            )

        return sale


    # Obtener detalles de venta
    @staticmethod
    def get_sale_details(sale_id: int):

        return [
            detail
            for detail in sale_details_data
            if detail.sale_id == sale_id
        ]


    # Crear venta
    @staticmethod
    def create_sale(dto: SaleCreateDTO):

        new_id = max((s.id for s in sales_data), default=0) + 1

        now = datetime.now(timezone.utc)

        sale = SaleResponseDTO(
            id = new_id,
            folio = f"SALE-{new_id:03}",
            location_id = dto.location_id,
            datetime = now,
            total = dto.total,
            status = dto.status,
            created_at = now,
            updated_at = now
        )

        sales_data.append(sale)

        return sale


    # Actualizar venta
    @staticmethod
    def update_sale(dto: SaleUpdateDTO):

        sale = SaleService.find_sale(dto.id)

        sale.location_id = dto.location_id
        sale.total = dto.total
        sale.status = dto.status
        sale.updated_at = datetime.now(timezone.utc)

        return sale


    # Eliminar venta
    @staticmethod
    def delete_sale(sale_id: int):

        sale = SaleService.find_sale(sale_id)

        sales_data.remove(sale)

        return sale


    # Recalcular total automáticamente
    @staticmethod
    def calculate_total(sale_id: int):

        details = SaleService.get_sale_details(sale_id)

        total = sum(detail.subtotal for detail in details)

        sale = SaleService.find_sale(sale_id)

        sale.total = total

        return sale