
from sqlmodel import SQLModel


class CartItemCreate(SQLModel):
    cart_id:int
    product_id:int
    quantity:int
    
class CartItemRead(SQLModel):
    id:int
    cart_id:int
    product_id:int
    product_id:int
    quantity:int
    