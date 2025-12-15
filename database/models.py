from sqlalchemy import Column, Integer, String, DateTime, UniqueConstraint
from datetime import datetime
from .db import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    company = Column(String)
    location = Column(String)
    tags = Column(String)
    source = Column(String)
    apply_url = Column(String, unique=True)
    posted_at = Column(DateTime, default=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("apply_url", name="uq_apply_url"),
    )
