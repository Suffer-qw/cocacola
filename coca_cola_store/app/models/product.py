from ..extensions import db
class Product(db.Model):
 __tablename__="products"
 id=db.Column(db.Integer,primary_key=True)
 name=db.Column(db.String(120),nullable=False,index=True)
 slug=db.Column(db.String(140),unique=True,nullable=False,index=True)
 category=db.Column(db.String(60),nullable=False,index=True)
 description=db.Column(db.Text,nullable=False)
 volume=db.Column(db.String(40),nullable=False)
 price=db.Column(db.Numeric(10,2),nullable=False)
 stock_quantity=db.Column(db.Integer,nullable=False,default=0)
 image_url=db.Column(db.String(500))
 is_active=db.Column(db.Boolean,nullable=False,default=True)
 created_at=db.Column(db.DateTime,server_default=db.func.now(),nullable=False)
 @property
 def in_stock(self): return self.stock_quantity>0
