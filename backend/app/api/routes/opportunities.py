"""
Opportunities Routes
--------------------
Handles CRUD operations for Startup Opportunities.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.user import User
from app.models.opportunity import Opportunity
from app.schemas.schemas import OpportunityCreate, OpportunityOut
from app.api.deps import get_current_user

router = APIRouter(prefix="/opportunities", tags=["Opportunities"])

@router.get("/", response_model=list[OpportunityOut])
def list_opportunities(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all startup opportunities for the current user."""
    return db.query(Opportunity).filter(Opportunity.user_id == current_user.id).all()

@router.post("/", response_model=OpportunityOut, status_code=status.HTTP_201_CREATED)
def create_opportunity(
    payload: OpportunityCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new startup opportunity for validation."""
    opp = Opportunity(
        user_id=current_user.id,
        industry=payload.industry,
        description=f"{payload.name}: {payload.description}",
        status="draft"
    )
    db.add(opp)
    db.commit()
    db.refresh(opp)
    return opp

@router.get("/{id}", response_model=OpportunityOut)
def get_opportunity(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific startup opportunity by ID."""
    opp = db.query(Opportunity).filter(
        Opportunity.id == id, Opportunity.user_id == current_user.id
    ).first()
    if not opp:
        raise HTTPException(status_code=404, detail="Opportunity not found")
    return opp

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_opportunity(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a startup opportunity."""
    opp = db.query(Opportunity).filter(
        Opportunity.id == id, Opportunity.user_id == current_user.id
    ).first()
    if not opp:
        raise HTTPException(status_code=404, detail="Opportunity not found")
    
    db.delete(opp)
    db.commit()
    return None
