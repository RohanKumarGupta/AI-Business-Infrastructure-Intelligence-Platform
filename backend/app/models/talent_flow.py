"""
Talent Flow Model
------------------
Stores tracked job migrations of top talent.
"""

from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Date, DateTime

from app.core.database import Base


class TalentFlow(Base):
    __tablename__ = "talent_flows"

    id = Column(Integer, primary_key=True, index=True)
    person_linkedin_id = Column(String(255), nullable=True)
    from_company = Column(String(255), nullable=False)
    to_company = Column(String(255), nullable=False)
    seniority_level = Column(String(50), nullable=True) # e.g. L6, VP, Staff
    role = Column(String(100), nullable=True)
    change_date = Column(Date, nullable=True)
    detected_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
