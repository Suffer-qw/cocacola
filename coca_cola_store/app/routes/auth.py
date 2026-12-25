from flask import Blueprint,render_template,request,redirect,url_for,flash
from flask_login import login_user,logout_user,current_user
from ..models import User
from ..services.auth_service import register_customer
bp=Blueprint("auth",__name__)
@bp.route("/register",methods=["GET","POST"])
def register():
 if current_user.is_authenticated: return redirect(url_for("store.index"))
 if request.method=="POST":
  user,error=register_customer(request.form.get("username",""),request.form.get("email",""),request.form.get("password",""))
  if error: flash(error,"error")
  else: login_user(user); flash("Аккаунт успешно создан.","success"); return redirect(url_for("store.index"))
 return render_template("auth/register.html")
@bp.route("/login",methods=["GET","POST"])
def login():
 if current_user.is_authenticated: return redirect(url_for("store.index"))
 if request.method=="POST":
  value=request.form.get("login","").strip(); user=User.query.filter((User.username==value)|(User.email==value.lower())).first()
  if user and user.check_password(request.form.get("password","")):
   login_user(user,remember=bool(request.form.get("remember"))); flash("Вы вошли в аккаунт.","success"); return redirect(url_for("admin.dashboard" if user.is_admin else "store.index"))
  flash("Неверный логин или пароль.","error")
 return render_template("auth/login.html")
@bp.post("/logout")
def logout(): logout_user(); flash("Вы вышли из аккаунта.","info"); return redirect(url_for("store.index"))
