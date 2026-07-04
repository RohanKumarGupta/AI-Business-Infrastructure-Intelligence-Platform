/**
 * Validation Reports Listing Page
 * --------------------------------
 * Lists all completed Validation Scans for quick access.
 */

'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { listOpportunities } from '@/lib/api';
import type { Opportunity } from '@/lib/types';

export default function ReportsPage() {
    const router = useRouter();
    const [scans, setScans] = useState<Opportunity[]>([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const token = localStorage.getItem('token');
        if (!token) { router.push('/login'); return; }
        fetchScans();
    }, [router]);

    const fetchScans = async () => {
        try {
            const data = await listOpportunities();
            setScans(data.filter(opp => opp.status === 'completed'));
        } catch { }
        setLoading(false);
    };

    return (
        <div style={{ minHeight: '100vh', padding: '32px' }}>
            <div style={{ maxWidth: '900px', margin: '0 auto' }}>
                <button onClick={() => router.push('/dashboard')} style={{
                    background: 'none', border: 'none', color: '#34d399', cursor: 'pointer',
                    fontSize: '0.9rem', marginBottom: '24px',
                }}>← Back to Dashboard</button>

                <h1 style={{ fontSize: '1.8rem', fontWeight: 700, marginBottom: '8px' }}>
                    <span className="gradient-text" style={{
                        background: 'linear-gradient(135deg, #10b981, #06b6d4)',
                        WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent'
                    }}>Validation Scan Results</span>
                </h1>
                <p style={{ color: '#94a3b8', marginBottom: '32px' }}>
                    View the generated AI predictive scores and insights for your scanned startup ideas.
                </p>

                {loading ? (
                    <div className="loading-pulse" style={{ textAlign: 'center', padding: '60px', color: '#94a3b8' }}>
                        Loading scan results...
                    </div>
                ) : scans.length === 0 ? (
                    <div className="glass-card" style={{ padding: '60px', textAlign: 'center' }}>
                        <div style={{ fontSize: '3rem', marginBottom: '16px' }}>📊</div>
                        <h3 style={{ color: '#e2e8f0', marginBottom: '8px', fontWeight: 600 }}>No reports ready yet</h3>
                        <p style={{ color: '#94a3b8', marginBottom: '20px' }}>
                            Go to your Dashboard and trigger a Validation Scan on an idea.
                        </p>
                        <button className="btn-glow" onClick={() => router.push('/dashboard')}>Go to Dashboard</button>
                    </div>
                ) : (
                    <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
                        {scans.map((scan) => (
                            <div key={scan.id} className="glass-card" style={{
                                padding: '24px', cursor: 'pointer', transition: 'all 0.2s',
                            }} onClick={() => router.push(`/reports/${scan.id}`)}>
                                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                                    <div>
                                        <h3 style={{ fontWeight: 600, color: '#e2e8f0', marginBottom: '6px' }}>
                                            {scan.description?.substring(0, 40) || 'Untitled Startup'}...
                                        </h3>
                                        <p style={{ color: '#64748b', fontSize: '0.85rem' }}>
                                            Validated on {scan.updated_at ? new Date(scan.updated_at).toLocaleDateString() : 'N/A'}
                                        </p>
                                    </div>
                                    <div style={{ textAlign: 'right' }}>
                                        <div style={{ fontSize: '1.2rem', fontWeight: 700, color: '#34d399' }}>
                                            {scan.success_score ? scan.success_score.toFixed(1) : '0'} / 100
                                        </div>
                                        <p style={{ color: '#94a3b8', fontSize: '0.75rem' }}>Success Score</p>
                                    </div>
                                </div>
                            </div>
                        ))}
                    </div>
                )}
            </div>
        </div>
    );
}
