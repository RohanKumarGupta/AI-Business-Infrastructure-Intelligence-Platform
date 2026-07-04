/**
 * TypeScript Type Definitions
 * ----------------------------
 * Shared interfaces matching the backend Pydantic schemas.
 */

export interface User {
    id: number;
    email: string;
    role: 'admin' | 'user';
    is_active: boolean;
    created_at: string;
}

export interface Opportunity {
    id: number;
    user_id: number;
    industry: string | null;
    description: string | null;

    // AI Predictive Scores
    success_score: number | null;
    community_momentum_score: number | null;
    capital_efficiency_score: number | null;
    regulatory_risk_level: 'Low' | 'Medium' | 'High' | null;
    predicted_exit_probability: number | null;

    status: 'draft' | 'analyzing' | 'completed' | 'failed';
    created_at: string;
    updated_at: string;
}

export interface FailedStartup {
    id: number;
    name: string;
    industry: string | null;
    failure_reason: string | null;
    failure_date: string | null;
    total_funding: number | null;
    employee_count: number | null;
    lessons_learned: string | null;
}

export interface TalentFlow {
    id: number;
    person_linkedin_id: string | null;
    from_company: string;
    to_company: string;
    seniority_level: string | null;
    role: string | null;
    change_date: string | null;
    detected_at: string;
}

export interface RegulatoryEvent {
    id: number;
    title: string;
    summary: string | null;
    affected_industries: any;
    compliance_deadline: string | null;
    source_url: string | null;
    published_at: string | null;
}
