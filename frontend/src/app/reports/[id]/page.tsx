/**
 * Validation Report Detail Page
 * ------------------------------
 * Displays the AI validation scores and insights for a scanned Startup Idea.
 */

'use client';

import { useState, useEffect, use } from 'react';
import { useRouter } from 'next/navigation';
import { getOpportunity } from '@/lib/api';
import type { Opportunity } from '@/lib/types';
import {
    BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
} from 'recharts';

export default function ReportPage({ params }: { params: Promise<{ id: string }> }) {
    const resolvedParams = use(params);
    const router = useRouter();
    const [opp, setOpp] = useState<Opportunity | null>(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const token = localStorage.getItem('token');
        if (!token) { router.push('/login'); return; }
        fetchOpportunity();
    }, []);

    const fetchOpportunity = async () => {
        try {
            const data = await getOpportunity(parseInt(resolvedParams.id));
            setOpp(data);
        } catch { router.push('/reports'); }
        setLoading(false);
    };

    if (loading) return (
        <div style={{ minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <div className="loading-pulse" style={{ color: '#94a3b8', fontSize: '1.1rem' }}>Loading scan results...</div>
        </div>
    );

    if (!opp) return (
        <div style={{ minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <div style={{ textAlign: 'center' }}>
                <h2 style={{ color: '#e2e8f0', marginBottom: '12px' }}>Scan Results Not Found</h2>
                <button className="btn-glow" onClick={() => router.push('/reports')}>Back to Reports</button>
            </div>
        </div>
    );

    const getScoreColor = (score: number) => {
        if (score >= 80) return '#34d399'; // Emerald
        if (score >= 50) return '#fbbf24'; // Amber
        return '#fb7185'; // Rose
    };

    const getRiskColor = (risk: string | null) => {
        if (risk === 'Low') return '#34d399';
        if (risk === 'Medium') return '#fbbf24';
        return '#fb7185';
    };

    const isDone = opp.status === 'completed';

    // Dummy chart data based on scores for visual flair
    const momentumData = [
        { month: 'M1', score: (opp.community_momentum_score || 0) * 0.4 },
        { month: 'M2', score: (opp.community_momentum_score || 0) * 0.7 },
        { month: 'M3', score: opp.community_momentum_score || 0 },
    ];

    return (
        <div style={{ minHeight: '100vh', padding: '32px' }}>
            <div style={{ maxWidth: '1200px', margin: '0 auto' }}>
                {/* Header */}
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '32px' }}>
                    <div>
                        <button onClick={() => router.push('/reports')} style={{
                            background: 'none', border: 'none', color: '#10b981', cursor: 'pointer',
                            fontSize: '0.9rem', marginBottom: '12px',
                        }}>← Back to Validation Reports</button>
                        <h1 style={{ fontSize: '1.8rem', fontWeight: 700, marginBottom: '8px' }}>
                            Validation Scan Results
                        </h1>
                        <div style={{ display: 'flex', gap: '12px', alignItems: 'center' }}>
                            <span className={`badge ${isDone ? 'badge-completed' : 'badge-analyzing'}`}>
                                {isDone ? '✓ Completed' : 'Scanning...'}
                            </span>
                            <span style={{ color: '#64748b', fontSize: '0.85rem' }}>
                                {opp.industry || 'General Idea'}
                            </span>
                        </div>
                    </div>
                </div>

                {/* Concept Overview */}
                <div className="glass-card" style={{ padding: '28px', marginBottom: '24px' }}>
                    <h2 style={{ fontSize: '1.2rem', fontWeight: 700, marginBottom: '16px', color: '#e2e8f0' }}>
                        Startup Concept Evaluated
                    </h2>
                    <p style={{ color: '#94a3b8', lineHeight: 1.8, fontSize: '0.95rem' }}>
                        {opp.description}
                    </p>
                </div>

                {/* Score Grid */}
                {isDone && (
                    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', gap: '16px', marginBottom: '24px' }}>

                        {/* Success Score Widget */}
                        <div className="glass-card" style={{ padding: '24px', display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
                            <div style={{ fontSize: '0.9rem', color: '#94a3b8', marginBottom: '16px' }}>Predictive Success Score</div>
                            <div style={{ position: 'relative', width: '120px', height: '120px' }}>
                                <svg width="120" height="120" viewBox="0 0 120 120" style={{ transform: 'rotate(-90deg)' }}>
                                    <circle cx="60" cy="60" r="50" fill="transparent" stroke="rgba(148,163,184,0.1)" strokeWidth="10" />
                                    <circle cx="60" cy="60" r="50" fill="transparent"
                                        stroke={getScoreColor(opp.success_score || 0)}
                                        strokeWidth="10" strokeDasharray={`${((opp.success_score || 0) / 100) * 314} 314`}
                                        strokeLinecap="round" style={{ transition: 'stroke-dasharray 1s ease-out' }} />
                                </svg>
                                <div style={{
                                    position: 'absolute', top: 0, left: 0, width: '100%', height: '100%',
                                    display: 'flex', alignItems: 'center', justifyContent: 'center',
                                    fontSize: '1.8rem', fontWeight: 800, color: '#e2e8f0'
                                }}>
                                    {Math.round(opp.success_score || 0)}
                                </div>
                            </div>
                        </div>

                        {/* Momentum Widget */}
                        <div className="glass-card" style={{ padding: '24px' }}>
                            <div style={{ fontSize: '0.9rem', color: '#94a3b8', marginBottom: '4px' }}>Community Momentum</div>
                            <div style={{ fontSize: '2rem', fontWeight: 800, color: '#60a5fa', marginBottom: '16px' }}>
                                {Math.round(opp.community_momentum_score || 0)} / 100
                            </div>
                            <div style={{ height: '80px', width: '100%' }}>
                                <ResponsiveContainer width="100%" height="100%">
                                    <BarChart data={momentumData}>
                                        <Bar dataKey="score" fill="#60a5fa" radius={[4, 4, 0, 0]} />
                                    </BarChart>
                                </ResponsiveContainer>
                            </div>
                        </div>

                        {/* Capital & Exit */}
                        <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
                            <div className="glass-card" style={{ padding: '20px', flex: 1 }}>
                                <div style={{ fontSize: '0.85rem', color: '#94a3b8', marginBottom: '4px' }}>Capital Efficiency Index</div>
                                <div style={{ fontSize: '1.5rem', fontWeight: 800, color: '#a78bfa' }}>
                                    {(opp.capital_efficiency_score || 0).toFixed(1)}x
                                </div>
                                <div style={{ fontSize: '0.75rem', color: '#64748b', marginTop: '4px' }}>Revenue per dollar burned</div>
                            </div>
                            <div className="glass-card" style={{ padding: '20px', flex: 1 }}>
                                <div style={{ fontSize: '0.85rem', color: '#94a3b8', marginBottom: '4px' }}>Predicted Exit Probability</div>
                                <div style={{ fontSize: '1.5rem', fontWeight: 800, color: '#f472b6' }}>
                                    {(opp.predicted_exit_probability || 0).toFixed(1)}%
                                </div>
                            </div>
                        </div>

                        {/* Regulatory Risk */}
                        <div className="glass-card" style={{ padding: '24px', display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center' }}>
                            <div style={{ fontSize: '0.9rem', color: '#94a3b8', marginBottom: '12px' }}>Regulatory Risk</div>
                            <div style={{
                                padding: '12px 32px', borderRadius: '12px', fontSize: '1.5rem', fontWeight: 800,
                                background: `${getRiskColor(opp.regulatory_risk_level)}20`,
                                color: getRiskColor(opp.regulatory_risk_level),
                                border: `1px solid ${getRiskColor(opp.regulatory_risk_level)}40`
                            }}>
                                {opp.regulatory_risk_level || 'Unknown'}
                            </div>
                            <div style={{ fontSize: '0.8rem', color: '#64748b', marginTop: '16px', textAlign: 'center' }}>
                                Assessed against latest {opp.industry} regulations
                            </div>
                        </div>

                    </div>
                )}
            </div>
        </div>
    );
}
