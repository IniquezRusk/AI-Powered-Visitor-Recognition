from database import SessionLocal
from db_models import RecognitionEvent

db = SessionLocal()

try:
    events = db.query(RecognitionEvent).all()

    for event in events:
        print(
            event.id,
            event.visitor_id,
            event.status,
            event.similarity,
            event.timestamp,
        )

finally:
    db.close()