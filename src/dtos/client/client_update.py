from pydantic import BaseModel, Field, EmailStr

class ClientUpdateDTO(BaseModel):
    id: int
    name: str
    phone: str = Field(min_lenght=10, max_lenght=10)
    email: EmailStr
    rfc: str = Field(min_lenght=12, max_lenght=12)