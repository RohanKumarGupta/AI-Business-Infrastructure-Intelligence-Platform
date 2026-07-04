"""
Scans Routes
------------
Handles manual validation scans for Startup Opportunities.
"""

import time
import asyncio
import random
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.user import User
from app.models.opportunity import Opportunity
from app.api.deps import get_current_user

router = APIRouter(prefix="/scans", tags=["Validation Scans"])

def run_mock_validation_scan(opp_id: int, db: Session):
    """
    Simulates a manual validation scan assigning generated scores 
    to replicate complex data pipelines.
    """
    time.sleep(3) # Simulate processing time
    opp = db.query(Opportunity).filter(Opportunity.id == opp_id).first()
    if opp:
        opp.status = "completed"
        opp.success_score = random.uniform(20.0, 95.0)
        opp.community_momentum_score = random.randint(10, 100)
        opp.capital_efficiency_score = random.uniform(0.5, 5.0)
        opp.regulatory_risk_level = random.choice(["Low", "Medium", "High"])
        opp.predicted_exit_probability = random.uniform(5.0, 80.0)
        db.commit()

@router.post("/run/{id}")
def run_validation_scan(
    id: int,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Trigger a manual validation scan for an opportunity."""
    opp = db.query(Opportunity).filter(
        Opportunity.id == id, Opportunity.user_id == current_user.id
    ).first()
    if not opp:
        raise HTTPException(status_code=404, detail="Opportunity not found")
    
    if opp.status == "analyzing":
        raise HTTPException(status_code=400, detail="Scan already in progress")

    opp.status = "analyzing"
    db.commit()

    background_tasks.add_task(run_mock_validation_scan, id, Session(bind=db.get_bind()))
    
    return {"message": "Validation scan started successfully", "task_id": f"scan_{id}", "status": "analyzing"}

@router.get("/status/{task_id}")
def get_scan_status(
    task_id: str,
    current_user: User = Depends(get_current_user)
):
    """Check the status of a validation scan."""
    # In a real app this would query celery/redis
    # For MVP we just return 'check the opportunity status directly'
    return {"task_id": task_id, "status": "unknown - query opportunity directly", "result": None}
