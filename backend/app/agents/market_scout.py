"""
Market Scout Agent
-------------------
Analyzes market trends, identifies problems, and generates
startup ideas for a given industry.

Uses LangChain with a mock/simulated pipeline so the platform
works without external API keys. Swap the LLM for production use.
"""

import json
import random
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

# ── Realistic mock data pools ───────────────────────────────────

TREND_POOLS = {
    "technology": [
        {"trend": "AI-Powered Developer Tools", "growth": "340%", "confidence": 0.92,
         "description": "Rapid adoption of AI coding assistants and automated testing platforms"},
        {"trend": "Edge Computing Expansion", "growth": "210%", "confidence": 0.87,
         "description": "Processing data closer to IoT devices reduces latency by 75%"},
        {"trend": "Zero-Trust Security Architecture", "growth": "180%", "confidence": 0.91,
         "description": "Enterprise shift from perimeter security to identity-based models"},
        {"trend": "WebAssembly in Production", "growth": "156%", "confidence": 0.78,
         "description": "Running native-speed code in browsers enabling new app categories"},
        {"trend": "Composable Enterprise Platforms", "growth": "125%", "confidence": 0.84,
         "description": "Modular architecture replacing monolithic enterprise software"},
    ],
    "healthcare": [
        {"trend": "AI Diagnostics", "growth": "280%", "confidence": 0.89,
         "description": "Machine learning models achieving radiologist-level accuracy"},
        {"trend": "Remote Patient Monitoring", "growth": "195%", "confidence": 0.86,
         "description": "Wearable devices enabling continuous health data collection"},
        {"trend": "Digital Therapeutics", "growth": "160%", "confidence": 0.82,
         "description": "FDA-approved software treatments for chronic conditions"},
        {"trend": "Genomic Medicine Personalization", "growth": "145%", "confidence": 0.88,
         "description": "Tailoring treatments based on individual genetic profiles"},
    ],
    "fintech": [
        {"trend": "Embedded Finance", "growth": "250%", "confidence": 0.90,
         "description": "Non-financial companies offering banking services natively"},
        {"trend": "DeFi Infrastructure", "growth": "190%", "confidence": 0.75,
         "description": "Institutional-grade decentralized finance tooling"},
        {"trend": "AI-Driven Underwriting", "growth": "170%", "confidence": 0.88,
         "description": "Real-time risk assessment using alternative data sources"},
        {"trend": "Open Banking APIs", "growth": "140%", "confidence": 0.91,
         "description": "Standardized APIs enabling financial data portability"},
    ],
    "default": [
        {"trend": "Sustainability Tech", "growth": "220%", "confidence": 0.85,
         "description": "Carbon tracking, green supply chain, and ESG reporting tools"},
        {"trend": "No-Code/Low-Code Platforms", "growth": "175%", "confidence": 0.88,
         "description": "Empowering non-developers to build business applications"},
        {"trend": "AI Content Generation", "growth": "310%", "confidence": 0.82,
         "description": "Automated creation of marketing, documentation, and media"},
        {"trend": "Cybersecurity Automation", "growth": "165%", "confidence": 0.90,
         "description": "AI-powered threat detection and automated incident response"},
    ],
}

PROBLEMS_POOL = [
    "High customer acquisition costs due to fragmented marketing channels",
    "Manual data entry causing 23% error rates in enterprise workflows",
    "Lack of real-time visibility into supply chain disruptions",
    "Small businesses unable to afford enterprise-grade security tools",
    "Compliance monitoring requires 40+ hours per week of manual review",
    "Cross-border payments take 3-5 days with excessive fees",
    "Healthcare providers struggling with interoperability between systems",
    "Developer teams spending 30% of time on infrastructure management",
]

STARTUP_IDEAS_POOL = [
    {
        "name": "AutoGuard AI",
        "description": "AI-powered cybersecurity platform that predicts and prevents threats before they occur",
        "target_market": "SMBs and mid-market enterprises",
        "revenue_model": "SaaS subscription ($99-$999/mo)",
        "competitive_advantage": "Predictive threat modeling using proprietary ML models",
    },
    {
        "name": "FlowSync",
        "description": "Intelligent workflow automation that learns from user behavior patterns",
        "target_market": "Enterprise operations teams",
        "revenue_model": "Per-seat licensing + usage-based pricing",
        "competitive_advantage": "Self-improving automation with zero-code setup",
    },
    {
        "name": "GreenMetrics",
        "description": "Carbon footprint tracking and optimization platform for supply chains",
        "target_market": "Manufacturing and logistics companies",
        "revenue_model": "Tiered SaaS ($199-$4999/mo)",
        "competitive_advantage": "Real-time carbon tracking with verified offset marketplace",
    },
    {
        "name": "MediLink Bridge",
        "description": "Healthcare interoperability platform connecting disparate EHR systems",
        "target_market": "Hospitals and clinic networks",
        "revenue_model": "Enterprise contracts + per-transaction fees",
        "competitive_advantage": "FHIR-native with AI-powered data normalization",
    },
    {
        "name": "PayStream Global",
        "description": "Instant cross-border payment infrastructure for emerging markets",
        "target_market": "Fintech companies and remittance services",
        "revenue_model": "Transaction fees (0.1-0.5%)",
        "competitive_advantage": "Multi-rail settlement in 190+ countries",
    },
]


def analyze_market(industry: str, project_name: str) -> Dict[str, Any]:
    """
    Run the Market Scout Agent.
    Analyzes trends, identifies problems, and suggests startup ideas.

    Args:
        industry: The target industry sector
        project_name: Name of the project for context

    Returns:
        Dictionary with trends, problems, startup_ideas, and sources
    """
    logger.info(f"Market Scout Agent analyzing: {industry} / {project_name}")

    # Select industry-specific or default trends
    industry_key = industry.lower() if industry.lower() in TREND_POOLS else "default"
    trends = TREND_POOLS[industry_key]

    # Randomly select 3-5 problems
    problems = random.sample(PROBLEMS_POOL, min(random.randint(3, 5), len(PROBLEMS_POOL)))

    # Select 2-3 startup ideas and customize them
    ideas = random.sample(STARTUP_IDEAS_POOL, min(random.randint(2, 3), len(STARTUP_IDEAS_POOL)))
    for idea in ideas:
        idea["relevance_score"] = round(random.uniform(0.7, 0.98), 2)

    # Build analysis summary
    raw_analysis = (
        f"## Market Analysis for {project_name}\n\n"
        f"### Industry: {industry}\n\n"
        f"**{len(trends)} key trends identified** with an average confidence "
        f"of {sum(t['confidence'] for t in trends)/len(trends):.0%}.\n\n"
        f"**{len(problems)} market problems** present significant opportunities.\n\n"
        f"**{len(ideas)} startup ideas** generated with high relevance scores.\n\n"
        f"### Key Insight\n"
        f"The {industry} sector shows strong growth signals, particularly in "
        f"AI-driven solutions that reduce operational costs. The convergence of "
        f"multiple trends suggests a window of opportunity for platforms that "
        f"combine automation with domain expertise."
    )

    sources = [
        {"name": "Gartner Hype Cycle 2025", "type": "Industry Report"},
        {"name": "CB Insights State of AI", "type": "Market Research"},
        {"name": "McKinsey Digital Trends", "type": "Consulting Report"},
        {"name": "Crunchbase Market Data", "type": "Investment Database"},
    ]

    result = {
        "trends": trends,
        "problems": problems,
        "startup_ideas": ideas,
        "sources": sources,
        "raw_analysis": raw_analysis,
    }

    logger.info(f"Market Scout Agent completed: {len(trends)} trends, {len(ideas)} ideas")
    return result
