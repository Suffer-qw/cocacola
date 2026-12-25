from flask import Blueprint,render_template,request,abort
from ..models import Product
from ..extensions import db
bp=Blueprint("store",__name__)
@bp.get("/")
def index():
 search=request.args.get("q","").strip(); category=request.args.get("category","").strip(); query=Product.query.filter_by(is_active=True)
 if search: query=query.filter(Product.name.ilike(f"%{search}%"))
 if category: query=query.filter_by(category=category)
 products=query.order_by(Product.category,Product.name).all(); categories=[r[0] for r in db.session.query(Product.category).filter_by(is_active=True).distinct().order_by(Product.category).all()]
 return render_template("store/index.html",products=products,categories=categories,search=search,selected_category=category)
@bp.get("/product/<slug>")
def detail(slug):
 product=Product.query.filter_by(slug=slug,is_active=True).first_or_404(); return render_template("store/product.html",product=product)
