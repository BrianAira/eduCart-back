from app.repositories.cart_repository import CartRepository
from app.schemas.cartItem import CartItemCreate
from sqlmodel import Session
from fastapi import HTTPException, status

class CartService:
    def __init__(self, session: Session):
        self.repo = CartRepository(session)

    def get_or_create_cart(self, user_id: int):
        cart = self.repo.get_by_user(user_id)
        if not cart:
            cart = self.repo.create_cart(user_id)
        return cart

    def add_item(self, user_id: int, item_data: CartItemCreate):
        cart = self.get_or_create_cart(user_id)
        return self.repo.add_item(cart.id, item_data.product_id, item_data.quantity)

    def get_cart_items(self, user_id: int):
        cart = self.repo.get_by_user(user_id)
        if not cart:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="El carrito está vacío o no existe."
            )
        return self.repo.get_items(cart.id)

    def remove_item(self, item_id: int):
        deleted = self.repo.delete_item(item_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="El producto no existe en el carrito."
            )
        return {"detail": "Producto eliminado del carrito"}
