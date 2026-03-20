from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    name: str
    phone_number: str
    email: EmailStr


class UserResponse(BaseModel):
    id: int
    name: str
    phone_number: str
    email: EmailStr

    class Config:
        from_attributes = True
