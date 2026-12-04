from activity import record_event

result = {
    "visitor_id": "visitor_001",
    "status": "recognized",
    "similarity": 0.87
}

record_event(result)

print("Event saved.")