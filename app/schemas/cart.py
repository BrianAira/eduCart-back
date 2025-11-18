from sqlmodel import SQLModel


class CartCreate(SQLModel):
    user_id:int
    
class CartRead(SQLModel):
    id:int
    user_id:int
    