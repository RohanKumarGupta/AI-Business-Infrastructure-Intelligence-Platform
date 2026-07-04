"""
Analysis Routes
----------------
POST /analysis/run/{project_id}  — trigger AI analysis (Celery task)
GET  /analysis/status/{task_id}  — check task status
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.user import User
from app.models.project import Project
from app.schemas.schemas import AnalysisRunResponse
from app.api.deps import get_current_user

router = APIRouter(prefix="/analysis", tags=["Analysis"])


@router.post("/run/{project_id}", response_model=AnalysisRunResponse)
def run_analysis(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Trigger AI analysis for a project.
    Runs Market Scout → Cost Optimizer → Feasibility agents in sequence.
    If Celery is available, runs as background task; otherwise runs synchronously.
    """
    project = (
        db.query(Project)
        .filter(Project.id == project_id, Project.user_id == current_user.id)
        .first()
    )
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if project.status == "analyzing":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Analysis is already running for this project",
        )

    # Update project status
    project.status = "analyzing"
    db.commit()

    # Try to dispatch to Celery; fall back to synchronous execution
    try:
        from app.workers.tasks import run_full_analysis
        result = run_full_analysis.delay(project_id)
        task_id = result.id
    except Exception:
        # Celery not available – run synchronously
        from app.agents.orchestrator import run_analysis_sync
        run_analysis_sync(project_id)
        task_id = "sync-completed"

    return AnalysisRunResponse(
        project_id=project_id,
        task_id=task_id,
        status="analyzing",
        message="Analysis started. Check project status for updates.",
    )


@router.get("/status/{task_id}")
def get_task_status(task_id: str):
    """Check the status of a Celery background task."""
    if task_id == "sync-completed":
        return {"task_id": task_id, "status": "completed", "result": "Analysis completed synchronously"}

    try:
        from app.workers.celery_app import celery_app
        result = celery_app.AsyncResult(task_id)
        return {
            "task_id": task_id,
            "status": result.status,
            "result": str(result.result) if result.result else None,
        }
    except Exception:
        return {"task_id": task_id, "status": "unknown", "result": None}
