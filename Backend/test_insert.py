from database import SessionLocal
from db_models import Visitor

db = SessionLocal()

try:
    visitor = Visitor(
        visitor_id="visitor_001",
        name="Dr. Smith",
        email="drsmith@example.com",
        department="Computer Science",
        role="Professor",
    )
    db.add(visitor)
    db.commit()
    print("Visitor inserted successfully.")
finally:
    db.close()
