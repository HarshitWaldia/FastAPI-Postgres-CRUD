from pydantic import EmailStr, BaseModel
from typing import Optional

class UserBase(BaseModel):
    name: str
    email: EmailStr

class Create(UserBase):
    pass

class Update(UserBase):
    name: Optional[str] = None
    email: Optional[EmailStr] = None

class Delete(UserBase):
    pass

class User(UserBase):
    id: int 
    class Config:
        from_attributes = True
