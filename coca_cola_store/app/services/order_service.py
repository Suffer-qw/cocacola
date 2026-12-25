from ..extensions import db
from ..models import Product,Order,OrderItem
from .cart_service import get_cart_items,clear_cart
class OrderError(Exception): pass
def create_order(user):
 items,total=get_cart_items()
 if not items: raise OrderError("Корзина пуста.")
 for item in items:
  product=db.session.get(Product,item["product"].id)
  if not product or product.stock_quantity<item["quantity"]: db.session.rollback(); raise OrderError(f"Недостаточно товара «{item['product'].name}» на складе.")
 order=Order(user_id=user.id,total_amount=total,status="Новый"); db.session.add(order); db.session.flush()
 for item in items:
  product=db.session.get(Product,item["product"].id); product.stock_quantity-=item["quantity"]
  db.session.add(OrderItem(order_id=order.id,product_id=product.id,product_name=product.name,unit_price=product.price,quantity=item["quantity"]))
 db.session.commit(); clear_cart(); return order
