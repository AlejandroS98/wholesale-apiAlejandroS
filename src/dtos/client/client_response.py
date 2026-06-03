from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
from typing import List
from dtos.location.location_response import LocationResponseDTO

#Alejandro Sanchez Salazar 

class ClientResponseDTO(BaseModel):
    id: int
    name: str
    phone: str = Field(min_lenght=10, max_lenght=10)
    email: EmailStr
    rfc: str = Field(min_lenght=12, max_lenght=12)
    active: bool
    created_at: datetime
    updated_at: datetime 

locations: List[LocationResponseDTO] = []

class config:
    from_atributes = True