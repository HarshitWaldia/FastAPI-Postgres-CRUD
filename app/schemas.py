from pydantic import EmailStr, BaseModel
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    name:str
    email: EmailStr
class Create(UserBase):
    ...
class Update(UserBase):
    name:Optional[str]=None
    email:Optional[EmailStr]=None
class Delete(UserBase):
    ...
class User(UserBase):
    id : int
    class config:
        orm_mode=True