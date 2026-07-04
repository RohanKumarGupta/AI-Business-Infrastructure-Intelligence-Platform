"""
Agent Orchestrator
-------------------
Coordinates all three AI agents in sequence:
1. Market Scout → 2. Cost Optimizer → 3. Feasibility Agent
Then generates the final report and stores results in the database.
"""

import logging
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models.project import Project
from app.models.market_data import MarketData
from app.models.cost_model import CostModel
from app.models.simulation import Simulation
from app.models.report import Report

from app.agents.market_scout import analyze_market
from app.agents.cost_optimizer import estimate_costs
from app.agents.feasibility import analyze_feasibility

logger = logging.getLogger(__name__)


def run_analysis_sync(project_id: int) -> dict:
    """
    Run the full AI analysis pipeline synchronously.
    Called either directly by the API or by the Celery worker.

    Steps:
        1. Market Scout Agent — analyze trends & generate ideas
        2. Cost Optimizer Agent — estimate infrastructure costs
        3. Feasibility Agent — calculate TAM, ROI, risk
        4. Generate and save final report

    Args:
        project_id: The project to analyze

    Returns:
        Dictionary with analysis results summary
    """
    db: Session = SessionLocal()

    try:
        # Fetch project
        project = db.query(Project).filter(Project.id == project_id).first()
        if not project:
            raise ValueError(f"Project {project_id} not found")

        industry = project.industry or "technology"
        project_name = project.name

        logger.info(f"Starting full analysis for project: {project_name} (ID: {project_id})")

        # ── Step 1: Market Scout Agent ──────────────────────────
        logger.info("Step 1/4: Running Market Scout Agent...")
        market_result = analyze_market(industry, project_name)

        # Save market data
        existing_md = db.query(MarketData).filter(MarketData.project_id == project_id).first()
        if existing_md:
            db.delete(existing_md)
            db.flush()

        market_data = MarketData(
            project_id=project_id,
            trends=market_result["trends"],
            problems=market_result["problems"],
            startup_ideas=market_result["startup_ideas"],
            sources=market_result["sources"],
            raw_analysis=market_result["raw_analysis"],
        )
        db.add(market_data)
        db.flush()

        # ── Step 2: Cost Optimizer Agent ────────────────────────
        logger.info("Step 2/4: Running Cost Optimization Agent...")
        cost_result = estimate_costs(industry, project_name, market_result)

        existing_cm = db.query(CostModel).filter(CostModel.project_id == project_id).first()
        if existing_cm:
            db.delete(existing_cm)
            db.flush()

        cost_model = CostModel(
            project_id=project_id,
            compute_cost=cost_result["compute_cost"],
            storage_cost=cost_result["storage_cost"],
            network_cost=cost_result["network_cost"],
            total_monthly=cost_result["total_monthly"],
            total_yearly=cost_result["total_yearly"],
            architecture=cost_result["architecture"],
            cost_breakdown=cost_result["cost_breakdown"],
            optimization_tips=cost_result["optimization_tips"],
            raw_analysis=cost_result["raw_analysis"],
        )
        db.add(cost_model)
        db.flush()

        # ── Step 3: Feasibility Agent ───────────────────────────
        logger.info("Step 3/4: Running Feasibility Agent...")
        feasibility_result = analyze_feasibility(
            industry, project_name, market_result, cost_result
        )

        existing_sim = db.query(Simulation).filter(Simulation.project_id == project_id).first()
        if existing_sim:
            db.delete(existing_sim)
            db.flush()

        simulation = Simulation(
            project_id=project_id,
            tam=feasibility_result["tam"],
            sam=feasibility_result["sam"],
            som=feasibility_result["som"],
            roi_percentage=feasibility_result["roi_percentage"],
            risk_score=feasibility_result["risk_score"],
            payback_months=feasibility_result["payback_months"],
            risk_factors=feasibility_result["risk_factors"],
            growth_projection=feasibility_result["growth_projection"],
            competitive_analysis=feasibility_result["competitive_analysis"],
            raw_analysis=feasibility_result["raw_analysis"],
        )
        db.add(simulation)
        db.flush()

        # ── Step 4: Generate Report ─────────────────────────────
        logger.info("Step 4/4: Generating final report...")
        report_content = _build_report(project_name, industry, market_result, cost_result, feasibility_result)

        existing_report = db.query(Report).filter(Report.project_id == project_id).first()
        if existing_report:
            db.delete(existing_report)
            db.flush()

        report = Report(
            project_id=project_id,
            title=f"Business Intelligence Report: {project_name}",
            executive_summary=report_content["executive_summary"],
            content=report_content["sections"],
            recommendations=report_content["recommendations"],
        )
        db.add(report)

        # Update project status
        project.status = "completed"
        db.commit()

        logger.info(f"Analysis completed for project: {project_name}")
        return {"status": "completed", "project_id": project_id}

    except Exception as e:
        logger.error(f"Analysis failed for project {project_id}: {str(e)}")
        # Mark project as failed
        project = db.query(Project).filter(Project.id == project_id).first()
        if project:
            project.status = "failed"
            db.commit()
        raise

    finally:
        db.close()


def _build_report(
    project_name: str,
    industry: str,
    market: dict,
    cost: dict,
    feasibility: dict,
) -> dict:
    """Build a structured report from all agent outputs."""

    executive_summary = (
        f"This report presents a comprehensive business intelligence analysis "
        f"for {project_name} in the {industry} sector. "
        f"Our AI agents identified {len(market.get('trends', []))} key market trends, "
        f"estimated monthly infrastructure costs of ${cost.get('total_monthly', 0):,.2f}, "
        f"and calculated a projected ROI of {feasibility.get('roi_percentage', 0):.1f}% "
        f"over a 3-year horizon. "
        f"The overall risk score is {feasibility.get('risk_score', 0):.0f}/100, "
        f"indicating a {'favorable' if feasibility.get('risk_score', 50) < 50 else 'moderate'} "
        f"risk profile. The total addressable market is estimated at "
        f"${feasibility.get('tam', 0):,.0f}."
    )

    sections = [
        {
            "title": "Market Analysis",
            "content": market.get("raw_analysis", ""),
            "data": {
                "trends": market.get("trends", []),
                "problems": market.get("problems", []),
                "startup_ideas": market.get("startup_ideas", []),
            },
        },
        {
            "title": "Infrastructure & Cost Analysis",
            "content": cost.get("raw_analysis", ""),
            "data": {
                "cost_breakdown": cost.get("cost_breakdown", []),
                "architecture": cost.get("architecture", {}),
                "optimization_tips": cost.get("optimization_tips", []),
            },
        },
        {
            "title": "Feasibility & Financial Projections",
            "content": feasibility.get("raw_analysis", ""),
            "data": {
                "growth_projection": feasibility.get("growth_projection", {}),
                "competitive_analysis": feasibility.get("competitive_analysis", []),
            },
        },
    ]

    recommendations = [
        f"Target {industry} vertical with AI-first platform approach",
        f"Plan for ${cost.get('total_monthly', 0):,.0f}/month infrastructure budget",
        f"Pursue {'aggressive' if feasibility.get('roi_percentage', 0) > 100 else 'measured'} growth strategy",
        "Implement the suggested cost optimizations to reduce burn rate",
        "Build MVP within 3 months to validate market assumptions",
        "Secure seed funding based on projected SOM and growth trajectory",
    ]

    return {
        "executive_summary": executive_summary,
        "sections": sections,
        "recommendations": recommendations,
    }
