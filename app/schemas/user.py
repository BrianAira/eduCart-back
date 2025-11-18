
from sqlmodel import SQLModel


class UserCreate(SQLModel):
    username:str
    password:str
    
    

class UserRead(SQLModel):
    id:int
    username:str
    role:str
    
class UserLogin(SQLModel):
    username:str
    password:str
    
class LoginResponse(SQLModel):
    access_token:str
    token_type:str="bearer"
    username:str
    role:str