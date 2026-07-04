"""
Regulatory Events Model
------------------------
Stores scraped regulations to identify arbitrage opportunities.
"""

from sqlalchemy import Column, Integer, String, Text, Date, JSON

from app.core.database import Base


class RegulatoryEvent(Base):
    __tablename__ = "regulatory_events"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False)
    summary = Column(Text, nullable=True)
    affected_industries = Column(JSON, nullable=True) # Stored as JSON list in SQLite
    compliance_deadline = Column(Date, nullable=True)
    source_url = Column(Text, nullable=True)
    published_at = Column(Date, nullable=True)
