import os
from flask import Flask, render_template
from config import Config
from .extensions import db, login_manager, csrf
def create_app(config_class=Config):
 app=Flask(__name__,instance_relative_config=True)
 app.config.from_object(config_class)
 os.makedirs(app.instance_path,exist_ok=True)
 db.init_app(app); login_manager.init_app(app); csrf.init_app(app)
 login_manager.login_view="auth.login"
 login_manager.login_message="Войдите в аккаунт, чтобы продолжить."
 from . import models
 from .routes.auth import bp as auth_bp
 from .routes.store import bp as store_bp
 from .routes.cart import bp as cart_bp
 from .routes.orders import bp as orders_bp
 from .routes.admin import bp as admin_bp
 app.register_blueprint(auth_bp); app.register_blueprint(store_bp); app.register_blueprint(cart_bp); app.register_blueprint(orders_bp); app.register_blueprint(admin_bp)
 @app.context_processor
 def globals_for_templates():
  from .services.cart_service import cart_count
  return {"cart_count":cart_count()}
 @app.errorhandler(403)
 def forbidden(e): return render_template("errors/error.html",code=403,message="У вас недостаточно прав."),403
 @app.errorhandler(404)
 def not_found(e): return render_template("errors/error.html",code=404,message="Страница не найдена."),404
 @app.cli.command("init-db")
 def init_db():
  db.create_all()
  from .services.catalog_service import seed_products
  seed_products()
  print("База данных подготовлена.")
 @app.cli.command("create-admin")
 def create_admin():
  import getpass
  from .models import User
  username=input("Логин: ").strip(); email=input("Email: ").strip().lower(); password=getpass.getpass("Пароль (от 8 символов): ")
  if len(password)<8: print("Пароль слишком короткий."); return
  if User.query.filter((User.username==username)|(User.email==email)).first(): print("Логин или email уже заняты."); return
  user=User(username=username,email=email,role="admin"); user.set_password(password); db.session.add(user); db.session.commit(); print("Администратор создан.")
 return app
