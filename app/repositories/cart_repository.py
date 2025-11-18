from typing import Optional, List
from sqlmodel import Session, select
from app.models.cart import Cart
# from app.models.cartItem import CartItem

class CartRepository:
    def __init__(self, session: Session):
        self.session = session

    
    def get_by_user(self, user_id: int) -> Optional[Cart]:
        return self.session.exec(select(Cart).where(Cart.user_id == user_id)).first()

    
    def create_cart(self, user_id: int) -> Cart:
        cart = Cart(user_id=user_id)
        self.session.add(cart)
        self.session.commit()
        self.session.refresh(cart)
        return cart

    
    # def add_item(self, cart_id: int, product_id: int, quantity: int) -> CartItem:
    #     item = self.session.exec(
    #         select(CartItem).where(
    #             CartItem.cart_id == cart_id, CartItem.product_id == product_id
    #         )
    #     ).first()

    #     if item:
    #         item.quantity += quantity
    #     else:
    #         item = CartItem(cart_id=cart_id, product_id=product_id, quantity=quantity)
    #         self.session.add(item)

    #     self.session.commit()
    #     self.session.refresh(item)
    #     return item

    
    # def get_items(self, cart_id: int) -> List[CartItem]:
    #     return self.session.exec(select(CartItem).where(CartItem.cart_id == cart_id)).all()

    
    # def delete_item(self, item_id: int) -> bool:
    #     item = self.session.get(CartItem, item_id)
    #     if not item:
    #         return False
    #     self.session.delete(item)
    #     self.session.commit()
    #     return True
