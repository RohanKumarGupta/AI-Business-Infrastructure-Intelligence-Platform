"""
User Model
-----------
Stores registered users with role-based access control.
Roles: 'founder' | 'investor' | 'analyst' | 'admin'
"""

from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.orm import relationship

from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=True) # Nullable for OAuth support
    mfa_secret = Column(String(255), nullable=True)
    role = Column(String(50), default="founder", nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    # Relationships
    opportunities = relationship("Opportunity", back_populates="owner", cascade="all, delete-orphan")
