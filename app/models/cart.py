

from typing import List
from sqlmodel import Field, Relationship, SQLModel


class Cart(SQLModel, table=True):
    id: int=Field(default=None, primary_key=True, index=True)
    
    user_id:int=Field(foreign_key="user.id")
    
    # items:List["CartItem"]=Relationship(back_populates="cart")