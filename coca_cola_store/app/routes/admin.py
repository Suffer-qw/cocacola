from functools import wraps
from decimal import Decimal,InvalidOperation
from flask import Blueprint,render_template,request,redirect,url_for,flash,abort
from flask_login import login_required,current_user
from ..extensions import db
from ..models import Product,Order,User
bp=Blueprint("admin",__name__,url_prefix="/admin")
def admin_required(fn):
 @wraps(fn)
 @login_required
 def wrapped(*a,**kw):
  if not current_user.is_admin: abort(403)
  return fn(*a,**kw)
 return wrapped
@bp.get("/")
@admin_required
def dashboard():
 products=Product.query.order_by(Product.name).all(); orders=Order.query.order_by(Order.created_at.desc()).all(); stats={"products":Product.query.count(),"orders":Order.query.count(),"users":User.query.count()}; return render_template("admin/dashboard.html",products=products,orders=orders,stats=stats)
@bp.route("/products/new",methods=["GET","POST"])
@bp.route("/products/<int:product_id>/edit",methods=["GET","POST"])
@admin_required
def product_form(product_id=None):
 product=db.session.get(Product,product_id) if product_id else Product()
 if product_id and not product: abort(404)
 if request.method=="POST":
  try: price=Decimal(request.form.get("price","0").replace(",",".")); stock=int(request.form.get("stock_quantity","0"))
  except (InvalidOperation,ValueError): price=Decimal("-1"); stock=-1
  name=request.form.get("name","").strip(); slug=request.form.get("slug","").strip().lower(); category=request.form.get("category","").strip(); volume=request.form.get("volume","").strip(); description=request.form.get("description","").strip()
  if not all([name,slug,category,volume,description]) or price<0 or stock<0: flash("Проверьте поля, цену и остаток.","error")
  else:
   product.name=name; product.slug=slug; product.category=category; product.volume=volume; product.description=description; product.price=price; product.stock_quantity=stock; product.image_url=request.form.get("image_url","").strip(); product.is_active=bool(request.form.get("is_active")); db.session.add(product)
   try: db.session.commit(); flash("Товар сохранён.","success"); return redirect(url_for("admin.dashboard"))
   except Exception: db.session.rollback(); flash("Не удалось сохранить товар. Проверьте уникальность slug.","error")
 return render_template("admin/product_form.html",product=product)
@bp.post("/products/<int:product_id>/delete")
@admin_required
def delete_product(product_id):
 product=db.session.get(Product,product_id)
 if not product: abort(404)
 product.is_active=False; db.session.commit(); flash("Товар снят с публикации.","success"); return redirect(url_for("admin.dashboard"))
@bp.post("/orders/<int:order_id>/status")
@admin_required
def update_order(order_id):
 order=db.session.get(Order,order_id)
 if not order: abort(404)
 status=request.form.get("status")
 if status not in Order.STATUSES: flash("Недопустимый статус.","error")
 else: order.status=status; db.session.commit(); flash("Статус заказа обновлён.","success")
 return redirect(url_for("admin.dashboard"))
