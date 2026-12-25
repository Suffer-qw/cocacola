from flask_login import UserMixin
from werkzeug.security import generate_password_hash,check_password_hash
from ..extensions import db,login_manager
class User(UserMixin,db.Model):
 __tablename__="users"
 id=db.Column(db.Integer,primary_key=True)
 username=db.Column(db.String(40),unique=True,nullable=False,index=True)
 email=db.Column(db.String(120),unique=True,nullable=False,index=True)
 password_hash=db.Column(db.String(255),nullable=False)
 role=db.Column(db.String(20),nullable=False,default="customer")
 created_at=db.Column(db.DateTime,server_default=db.func.now(),nullable=False)
 orders=db.relationship("Order",back_populates="customer")
 def set_password(self,password): self.password_hash=generate_password_hash(password)
 def check_password(self,password): return check_password_hash(self.password_hash,password)
 @property
 def is_admin(self): return self.role=="admin"
@login_manager.user_loader
def load_user(user_id): return db.session.get(User,int(user_id))
