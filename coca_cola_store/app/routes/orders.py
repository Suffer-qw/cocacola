from flask import Blueprint,render_template,redirect,url_for,flash
from flask_login import login_required,current_user
from ..models import Order
from ..services.order_service import create_order,OrderError
bp=Blueprint("orders",__name__,url_prefix="/orders")
@bp.post("/checkout")
@login_required
def checkout():
 try: order=create_order(current_user); flash(f"Заказ №{order.id} оформлен.","success"); return redirect(url_for("orders.history"))
 except OrderError as error: flash(str(error),"error"); return redirect(url_for("cart.view"))
@bp.get("/")
@login_required
def history():
 orders=Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all(); return render_template("orders/history.html",orders=orders)
