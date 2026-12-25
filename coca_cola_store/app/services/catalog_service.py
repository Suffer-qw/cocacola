from decimal import Decimal
from ..extensions import db
from ..models import Product
DEMO=[
 dict(name="Coca-Cola Original",slug="coca-cola-original",category="Классическая",description="Знакомый освежающий вкус Coca-Cola. Лучше всего подавать охлаждённой.",volume="0,5 л",price=Decimal("390.00"),stock_quantity=45,image_url="https://images.unsplash.com/photo-1554866585-cd94860890b7?w=900"),
 dict(name="Coca-Cola Zero Sugar",slug="coca-cola-zero",category="Без сахара",description="Классический вкус Coca-Cola без сахара.",volume="0,5 л",price=Decimal("390.00"),stock_quantity=32,image_url="https://images.unsplash.com/photo-1629203851122-3726ecdf080e?w=900"),
 dict(name="Coca-Cola Vanilla",slug="coca-cola-vanilla",category="Вкусовая",description="Coca-Cola с мягкими ванильными нотами.",volume="0,33 л",price=Decimal("450.00"),stock_quantity=18,image_url="https://images.unsplash.com/photo-1581636625402-29b2a704ef13?w=900"),
 dict(name="Coca-Cola Cherry",slug="coca-cola-cherry",category="Вкусовая",description="Освежающий напиток с вишнёвым вкусом.",volume="0,33 л",price=Decimal("450.00"),stock_quantity=20,image_url="https://images.unsplash.com/photo-1581006852262-e4307cf6283a?w=900"),
 dict(name="Fanta Orange",slug="fanta-orange",category="Другие напитки",description="Яркий апельсиновый вкус для хорошего настроения.",volume="0,5 л",price=Decimal("370.00"),stock_quantity=26,image_url="https://images.unsplash.com/photo-1624517452488-04869289c4ca?w=900"),
 dict(name="Sprite",slug="sprite",category="Другие напитки",description="Лимонно-лаймовый вкус с освежающим характером.",volume="0,5 л",price=Decimal("370.00"),stock_quantity=29,image_url="https://images.unsplash.com/photo-1625772299848-391b6a87d7b3?w=900")
]
def seed_products():
 if Product.query.first(): return
 db.session.add_all(Product(**row) for row in DEMO); db.session.commit()
