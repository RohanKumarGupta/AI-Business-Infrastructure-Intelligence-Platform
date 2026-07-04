"""
Celery Tasks
--------------
Background tasks that can be dispatched asynchronously.
"""

import logging
from app.workers.celery_app import celery_app

logger = logging.getLogger(__name__)


@celery_app.task(bind=True, name="run_full_analysis", max_retries=2)
def run_full_analysis(self, project_id: int) -> dict:
    """
    Celery task wrapper for the full analysis pipeline.
    Runs all three AI agents and generates the report.

    Args:
        project_id: The project to analyze

    Returns:
        Dictionary with analysis status
    """
    try:
        logger.info(f"Celery task started: analysis for project {project_id}")
        from app.agents.orchestrator import run_analysis_sync
        result = run_analysis_sync(project_id)
        logger.info(f"Celery task completed: project {project_id}")
        return result
    except Exception as exc:
        logger.error(f"Celery task failed: project {project_id} - {str(exc)}")
        raise self.retry(exc=exc, countdown=10)
