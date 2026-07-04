"""
Opportunity Model
------------------
Represents a startup idea or market opportunity with predictive scores.
"""

from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship

from app.core.database import Base


class Opportunity(Base):
    __tablename__ = "opportunities"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    industry = Column(String(100), nullable=True)
    description = Column(Text, nullable=True)
    
    # AI Predictive Scores
    success_score = Column(Float, nullable=True) # 0-100
    community_momentum_score = Column(Integer, nullable=True) # 0-100
    capital_efficiency_score = Column(Float, nullable=True) # e.g. burn multiple
    regulatory_risk_level = Column(String(20), nullable=True) # Low, Medium, High
    predicted_exit_probability = Column(Float, nullable=True) # 0-100
    
    status = Column(String(50), default="analyzing") # analyzing | completed | failed
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # Relationships
    owner = relationship("User", back_populates="opportunities")
