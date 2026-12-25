from ..extensions import db
from ..models import User
def register_customer(username,email,password):
 username=username.strip(); email=email.strip().lower()
 if not 3<=len(username)<=40: return None,"Логин должен содержать от 3 до 40 символов."
 if "@" not in email or len(email)>120: return None,"Укажите корректный email."
 if len(password)<8: return None,"Пароль должен содержать минимум 8 символов."
 if User.query.filter((User.username==username)|(User.email==email)).first(): return None,"Такой логин или email уже зарегистрирован."
 user=User(username=username,email=email,role="customer"); user.set_password(password); db.session.add(user); db.session.commit()
 return user,None
