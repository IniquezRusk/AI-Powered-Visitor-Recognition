from database import SessionLocal
from db_models import Visitor

db = SessionLocal()

try:
    visitors = db.query(Visitor).all()

    for visitor in visitors:
        print(
            visitor.id,
            visitor.visitor_id,
            visitor.name
        )

finally:
    db.close()