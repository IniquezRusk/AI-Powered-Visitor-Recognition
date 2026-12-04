from database import SessionLocal
from db_models import Visitor

def get_visitor(visitor_id: str):
    db = SessionLocal()

    try:
        return (
            db.query(Visitor)
            .filter(
                Visitor.visitor_id == visitor_id
            )
            .first()
        )
    finally:
        db.close()