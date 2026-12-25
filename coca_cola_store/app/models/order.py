from ..extensions import db
class Order(db.Model):
 __tablename__="orders"
 STATUSES=("Новый","Подтверждён","Собирается","Доставлен","Отменён")
 id=db.Column(db.Integer,primary_key=True)
 user_id=db.Column(db.Integer,db.ForeignKey("users.id"),nullable=False,index=True)
 status=db.Column(db.String(30),nullable=False,default="Новый")
 total_amount=db.Column(db.Numeric(10,2),nullable=False)
 created_at=db.Column(db.DateTime,server_default=db.func.now(),nullable=False)
 customer=db.relationship("User",back_populates="orders")
 items=db.relationship("OrderItem",back_populates="order",cascade="all, delete-orphan")
