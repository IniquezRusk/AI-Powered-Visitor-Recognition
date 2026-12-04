from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime
)

from database import Base

class Visitor(Base):
    __tablename__ = "visitors"

    id = Column(Integer, primary_key=True)

    visitor_id = Column(
        String,
        unique=True,
        nullable=False
    )

    name = Column(String)
    email = Column(String)
    department = Column(String)
    role = Column(String)

class RecognitionEvent(Base):
    __tablename__ = "recognition_events"

    id = Column(Integer, primary_key=True)

    visitor_id= Column(String)
    status = Column(String)
    similarity = Column(Float)
    timestamp = Column(DateTime)