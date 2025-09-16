from pydantic import BaseModel
from typing import Optional

class SignUpModel(BaseModel):
    id: Optional[int]
    username: str
    email: str
    password: str  # Fixed spelling
    is_active: Optional[bool]
    is_staff: Optional[bool]

    class Config:
        orm_mode = True
        schema_extra = {
            'example': {
                "username": "sicario",
                "email": "sic@gmail.com",
                "password": "wdwqf",  # Fixed spelling
                "is_staff": False,
                "is_active": True
            }
        }


class Settings(BaseModel):
    authjwt_secret_key:str="e2b9f7492fa3ee27ae54bada93444d1e2cbc499d141de280b1ac1170dc92ca55"

class LoginModel(BaseModel):
    username:str
    password:str

class OrderModel(BaseModel):
    id :Optional[int]
    quantity :int
    order_status :Optional[str]="PENDING"
    pizza_size :Optional[str]="SMALL"
    user_id :Optional[int]

    class Config:
        orm_mode = True
        schema_extra = {
            'example': {
                "quantity": 2,
                "pizza_size":"LARGE"
                
            }
        }

class OrderStatusModel(BaseModel):
    order_status:Optional[str]="PENDING"

    class Config:
        orm_mode=True
        schema_extra={
            'example':{
                "order_status":"PENDING"
            }
        }