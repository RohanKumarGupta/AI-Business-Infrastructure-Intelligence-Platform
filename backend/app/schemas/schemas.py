"""
Pydantic Schemas
-----------------
Request and response models for all API endpoints.
Provides validation, serialization, and API documentation.
"""

from datetime import datetime
from typing import Optional, List, Any
from pydantic import BaseModel, EmailStr


# ──────────────────────────────────────────────────────────────────
# Auth Schemas
# ──────────────────────────────────────────────────────────────────

class AdminSetup(BaseModel):
    """Payload for one-time admin setup."""
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    """Login request body."""
    email: EmailStr
    password: str

class UserRegister(BaseModel):
    """Registration request body."""
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    """JWT token response."""
    access_token: str
    token_type: str = "bearer"
    user: "UserOut"

class UserOut(BaseModel):
    """Public user data (never exposes password)."""
    id: int
    email: str
    role: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

# ──────────────────────────────────────────────────────────────────
# Opportunity Schemas
# ──────────────────────────────────────────────────────────────────

class OpportunityCreate(BaseModel):
    name: str # Added name although taking it from description in the prompt
    description: str
    industry: Optional[str] = None

class OpportunityOut(BaseModel):
    id: int
    user_id: int
    industry: Optional[str]
    description: Optional[str]
    success_score: Optional[float]
    community_momentum_score: Optional[int]
    capital_efficiency_score: Optional[float]
    regulatory_risk_level: Optional[str]
    predicted_exit_probability: Optional[float]
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# Additional schemas for FailedStartups, TalentFlow, etc. will be added here
