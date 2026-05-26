from pydantic import BaseModel, Field, EmailStr
from datetime import datetime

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
