"""
Report Routes
--------------
GET  /reports/                 — list all reports for the user
GET  /reports/{project_id}     — get report for a project
GET  /reports/{project_id}/pdf — download the report as PDF
"""

import io
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.user import User
from app.models.project import Project
from app.models.report import Report
from app.schemas.schemas import ReportOut
from app.api.deps import get_current_user

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("/", response_model=List[ReportOut])
def list_reports(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List all reports for the current user's projects."""
    reports = (
        db.query(Report)
        .join(Project, Report.project_id == Project.id)
        .filter(Project.user_id == current_user.id)
        .order_by(Report.created_at.desc())
        .all()
    )
    return reports


@router.get("/{project_id}", response_model=ReportOut)
def get_report(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get the report for a specific project."""
    report = (
        db.query(Report)
        .join(Project, Report.project_id == Project.id)
        .filter(Report.project_id == project_id, Project.user_id == current_user.id)
        .first()
    )
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return report


@router.get("/{project_id}/pdf")
def download_report_pdf(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Generate and download the report as a PDF file."""
    report = (
        db.query(Report)
        .join(Project, Report.project_id == Project.id)
        .filter(Report.project_id == project_id, Project.user_id == current_user.id)
        .first()
    )
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")

    project = db.query(Project).filter(Project.id == project_id).first()

    # Generate PDF in-memory
    from app.services.pdf_generator import generate_report_pdf
    pdf_bytes = generate_report_pdf(project, report)

    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'attachment; filename="report_{project_id}.pdf"'
        },
    )
