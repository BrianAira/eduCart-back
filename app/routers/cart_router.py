from fastapi import APIRouter, Depends
from sqlmodel import Session
from typing import List
from app.schemas.cartItem import CartItemCreate, CartItemRead
from app.services.cart_service import CartService
from app.core.database import get_session
from app.security.auth_utils import get_current_user


router = APIRouter(prefix="/cart", tags=["Cart"])

@router.get("/", response_model=List[CartItemRead])
def get_cart_items(
    session: Session = Depends(get_session),
    user=Depends(get_current_user),
):
    service = CartService(session)
    return service.get_cart_items(user.id)

@router.post("/add", response_model=CartItemRead)
def add_to_cart(
    item: CartItemCreate,
    session: Session = Depends(get_session),
    user=Depends(get_current_user),
):
    service = CartService(session)
    return service.add_item(user.id, item)

@router.delete("/{item_id}")
def remove_cart_item(
    item_id: int,
    session: Session = Depends(get_session),
):
    service = CartService(session)
    return service.remove_item(item_id)
