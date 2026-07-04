"""
Failed Startups Model
----------------------
Stores data on failed startups for autopsy analysis and learning.
"""

from sqlalchemy import Column, Integer, String, Date, Float, Text

from app.core.database import Base


class FailedStartup(Base):
    __tablename__ = "failed_startups"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    industry = Column(String(100), nullable=True)
    failure_reason = Column(String(50), nullable=True) # e.g., 'no_market', 'ran_out_cash'
    failure_date = Column(Date, nullable=True)
    total_funding = Column(Float, nullable=True)
    employee_count = Column(Integer, nullable=True)
    lessons_learned = Column(Text, nullable=True)
