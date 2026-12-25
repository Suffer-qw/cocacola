from flask import Blueprint,render_template,request,redirect,url_for,flash
from ..services.cart_service import add_product,remove_product,get_cart_items
bp=Blueprint("cart",__name__,url_prefix="/cart")
@bp.get("/")
def view():
 items,total=get_cart_items(); return render_template("store/cart.html",items=items,total=total)
@bp.post("/add/<int:product_id>")
def add(product_id):
 try: quantity=max(1,int(request.form.get("quantity",1)))
 except ValueError: quantity=1
 ok,message=add_product(product_id,quantity); flash(message,"success" if ok else "error"); return redirect(request.referrer or url_for("store.index"))
@bp.post("/remove/<int:product_id>")
def remove(product_id): remove_product(product_id); flash("Товар удалён из корзины.","info"); return redirect(url_for("cart.view"))
