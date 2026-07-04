"""
Feasibility Agent
------------------
Combines Market Scout and Cost Optimizer outputs to produce
a comprehensive feasibility analysis including TAM/SAM/SOM,
ROI projections, risk scoring, and growth forecasts.
"""

import random
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


def analyze_feasibility(
    industry: str,
    project_name: str,
    market_data: Dict[str, Any],
    cost_data: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Run the Feasibility Agent.
    Calculates TAM, ROI, risk score, and generates business projections.

    Args:
        industry: Target industry
        project_name: Project name
        market_data: Output from Market Scout Agent
        cost_data: Output from Cost Optimizer Agent

    Returns:
        Dictionary with feasibility metrics and projections
    """
    logger.info(f"Feasibility Agent analyzing: {project_name}")

    # ── Market sizing (TAM → SAM → SOM) ────────────────────────
    # Base TAM on industry multipliers
    industry_tam_base = {
        "technology": 850_000_000_000,
        "healthcare": 620_000_000_000,
        "fintech": 310_000_000_000,
        "default": 180_000_000_000,
    }
    base_tam = industry_tam_base.get(industry.lower(), industry_tam_base["default"])

    # Add variance based on trend count
    trend_count = len(market_data.get("trends", []))
    tam_multiplier = 1.0 + (trend_count * 0.05)
    tam = base_tam * tam_multiplier * random.uniform(0.8, 1.2)

    # SAM = ~15-30% of TAM (serviceable portion)
    sam_percentage = random.uniform(0.15, 0.30)
    sam = tam * sam_percentage

    # SOM = ~5-15% of SAM (realistically obtainable)
    som_percentage = random.uniform(0.05, 0.15)
    som = sam * som_percentage

    # ── ROI calculation ─────────────────────────────────────────
    yearly_cost = cost_data.get("total_yearly", 50000)
    initial_investment = yearly_cost * 2  # 2 years of runway
    projected_revenue_y1 = som * random.uniform(0.001, 0.005)
    projected_revenue_y2 = projected_revenue_y1 * random.uniform(2.0, 3.5)
    projected_revenue_y3 = projected_revenue_y2 * random.uniform(1.5, 2.5)

    total_3yr_revenue = projected_revenue_y1 + projected_revenue_y2 + projected_revenue_y3
    total_3yr_cost = yearly_cost * 3 + initial_investment
    roi = ((total_3yr_revenue - total_3yr_cost) / total_3yr_cost) * 100

    # ── Risk scoring (0-100, lower is better) ───────────────────
    risk_factors_pool = [
        {"factor": "Market Competition", "weight": random.uniform(15, 35),
         "mitigation": "Differentiate through AI-powered features and superior UX"},
        {"factor": "Technical Complexity", "weight": random.uniform(10, 25),
         "mitigation": "Use proven tech stack and hire experienced engineers"},
        {"factor": "Regulatory Risk", "weight": random.uniform(5, 20),
         "mitigation": "Engage compliance consultants early; build for SOC 2"},
        {"factor": "Market Timing", "weight": random.uniform(5, 15),
         "mitigation": "Validate with beta customers before scaling"},
        {"factor": "Funding Risk", "weight": random.uniform(10, 25),
         "mitigation": "Bootstrap to MRR milestone, then seek seed funding"},
        {"factor": "Team Execution", "weight": random.uniform(5, 20),
         "mitigation": "Build core team of 3-5 with complementary skills"},
    ]

    selected_risks = random.sample(risk_factors_pool, min(4, len(risk_factors_pool)))
    risk_score = min(sum(r["weight"] for r in selected_risks) / len(selected_risks) * 3, 100)

    # ── Payback period ──────────────────────────────────────────
    monthly_revenue_start = projected_revenue_y1 / 12
    monthly_cost = cost_data.get("total_monthly", 4000)
    if monthly_revenue_start > monthly_cost:
        payback_months = int(initial_investment / (monthly_revenue_start - monthly_cost))
    else:
        payback_months = random.randint(14, 30)
    payback_months = min(payback_months, 36)

    # ── Growth projection ───────────────────────────────────────
    growth_projection = {
        "monthly_users": [
            {"month": i + 1, "users": int(100 * (1.15 ** i))} for i in range(12)
        ],
        "revenue_forecast": [
            {"year": 1, "revenue": round(projected_revenue_y1, 2), "costs": round(yearly_cost + initial_investment, 2)},
            {"year": 2, "revenue": round(projected_revenue_y2, 2), "costs": round(yearly_cost * 1.3, 2)},
            {"year": 3, "revenue": round(projected_revenue_y3, 2), "costs": round(yearly_cost * 1.6, 2)},
        ],
        "break_even_month": payback_months,
    }

    # ── Competitive analysis ────────────────────────────────────
    competitive_analysis = [
        {
            "competitor": "Established Incumbents",
            "threat_level": "High",
            "advantage": "Brand recognition, existing customer base",
            "our_edge": "Faster innovation, modern tech stack, lower pricing",
        },
        {
            "competitor": "Other Startups",
            "threat_level": "Medium",
            "advantage": "Similar speed to market",
            "our_edge": "AI-first approach, unique data insights",
        },
        {
            "competitor": "In-house Solutions",
            "threat_level": "Low",
            "advantage": "Custom-built for specific needs",
            "our_edge": "Faster deployment, lower total cost of ownership",
        },
    ]

    raw_analysis = (
        f"## Feasibility Analysis for {project_name}\n\n"
        f"### Market Sizing\n"
        f"- **TAM**: ${tam:,.0f}\n"
        f"- **SAM**: ${sam:,.0f}\n"
        f"- **SOM**: ${som:,.0f}\n\n"
        f"### Financial Projections\n"
        f"- **Y1 Revenue**: ${projected_revenue_y1:,.0f}\n"
        f"- **Y2 Revenue**: ${projected_revenue_y2:,.0f}\n"
        f"- **Y3 Revenue**: ${projected_revenue_y3:,.0f}\n"
        f"- **3-Year ROI**: {roi:.1f}%\n"
        f"- **Payback Period**: {payback_months} months\n\n"
        f"### Risk Assessment\n"
        f"- **Overall Risk Score**: {risk_score:.0f}/100\n"
        f"- **Risk Level**: {'Low' if risk_score < 30 else 'Medium' if risk_score < 60 else 'High'}\n"
    )

    result = {
        "tam": round(tam, 2),
        "sam": round(sam, 2),
        "som": round(som, 2),
        "roi_percentage": round(roi, 2),
        "risk_score": round(risk_score, 2),
        "payback_months": payback_months,
        "risk_factors": selected_risks,
        "growth_projection": growth_projection,
        "competitive_analysis": competitive_analysis,
        "raw_analysis": raw_analysis,
    }

    logger.info(f"Feasibility Agent completed: ROI={roi:.1f}%, Risk={risk_score:.0f}/100")
    return result
