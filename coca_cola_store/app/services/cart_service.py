from ..extensions import db
from ..models import Product
from flask import session
def _cart(): return session.get("cart",{})
def add_product(product_id,quantity=1):
 product=db.session.get(Product,product_id)
 if not product or not product.is_active: return False,"Товар недоступен."
 cart=_cart(); new=int(cart.get(str(product_id),0))+quantity
 if quantity<1 or new>product.stock_quantity: return False,"Недостаточно товара на складе."
 cart[str(product_id)]=new; session["cart"]=cart; session.modified=True
 return True,f"«{product.name}» добавлен в корзину."
def remove_product(product_id):
 cart=_cart(); cart.pop(str(product_id),None); session["cart"]=cart; session.modified=True
def clear_cart(): session.pop("cart",None)
def get_cart_items():
 cart=_cart(); result=[]; total=0
 for key,qty in cart.items():
  if not str(key).isdigit(): continue
  product=db.session.get(Product,int(key))
  if product and product.is_active and int(qty)>0:
   subtotal=product.price*int(qty); result.append({"product":product,"quantity":int(qty),"subtotal":subtotal}); total+=subtotal
 return result,total
def cart_count(): return sum(int(q) for q in _cart().values())
