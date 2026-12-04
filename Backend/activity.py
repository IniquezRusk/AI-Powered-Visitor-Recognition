import json
from datetime import datetime, timezone

from database import SessionLocal
from db_models import RecognitionEvent

from pathlib import Path
from threading import Lock

EVENTS_FILE = (
    Path(__file__).resolve().parent
    / "data"
    / "recognition_events.jsonl"
)

_lock = Lock()


def record_event(result: dict):
    """Save recognition metadata without storing the uploaded image."""
    db = SessionLocal()

    try:
        event = RecognitionEvent(
            visitor_id=result.get("visitor_id"),
            status=result.get("status"),
            similarity=result.get("similarity"),
            timestamp=datetime.now(timezone.utc).isoformat(),
        )

        db.add(event)
        db.commit()

        return {
            "visitor_id": event.visitor_id,
            "status": event.status,
            "similarity": event.similarity,
        }

    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()


def get_events(limit: int = 50):
    """Return the most recent recognition events."""

def get_events(limit: int = 50):
    db = SessionLocal()

    try:
        events = (
            db.query(RecognitionEvent)
            .order_by(RecognitionEvent.timestamp.desc())
            .limit(limit)
            .all()
        )

        return [
            {
                "id": event.id,
                "visitor_id": event.visitor_id,
                "status": event.status,
                "similarity": event.similarity,
                "timestamp": (
                    event.timestamp.isoformat()
                    if event.timestamp
                    else None
                ),
            }
            for event in events
        ]

    finally:
        db.close()


def get_summary():
    """Calculate recognition statistics."""

    events = get_events(limit=100000)

    today = datetime.now(timezone.utc).date().isoformat()

    recognized = [
        event for event in events
        if event["status"] == "recognized"
    ]

    unique_visitors = {
        event["visitor_id"]
        for event in recognized
        if event["visitor_id"]
    }

    return {
        "total_events": len(events),
        "successful_recognitions": len(recognized),
        "unknown_attempts": sum(
            event["status"] == "unknown"
            for event in events
        ),
        "unique_visitors": len(unique_visitors),
        "events_today": sum(
            event["timestamp"].startswith(today)
            for event in events
        ),
    }