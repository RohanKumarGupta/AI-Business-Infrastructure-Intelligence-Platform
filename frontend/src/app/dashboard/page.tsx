/**
 * Dashboard Page
 * ----------------
 * Main dashboard for user-driven Startup validation and scouting.
 */

'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { listOpportunities, runValidationScan, deleteOpportunity } from '@/lib/api';
import type { Opportunity } from '@/lib/types';

export default function DashboardPage() {
    const router = useRouter();
    const [opportunities, setOpportunities] = useState<Opportunity[]>([]);
    const [user, setUser] = useState<any>(null);
    const [loading, setLoading] = useState(true);
    const [runningId, setRunningId] = useState<number | null>(null);

    useEffect(() => {
        const token = localStorage.getItem('token');
        if (!token) { router.push('/login'); return; }
        const u = localStorage.getItem('user');
        if (u) setUser(JSON.parse(u));
        fetchOpportunities();
    }, [router]);

    const fetchOpportunities = async () => {
        try {
            const data = await listOpportunities();
            setOpportunities(data);
        } catch { /* user might not be authed */ }
        setLoading(false);
    };

    const handleRunScan = async (id: number) => {
        setRunningId(id);
        try {
            await runValidationScan(id);
            setTimeout(() => fetchOpportunities(), 3000);
            setTimeout(() => { fetchOpportunities(); setRunningId(null); }, 6000);
        } catch { setRunningId(null); }
    };

    const handleDelete = async (id: number) => {
        if (!confirm('Delete this startup opportunity?')) return;
        await deleteOpportunity(id);
        fetchOpportunities();
    };

    const handleLogout = () => {
        localStorage.removeItem('token');
        localStorage.removeItem('user');
        router.push('/login');
    };

    const completedScans = opportunities.filter((p) => p.status === 'completed');
    const totalOpp = opportunities.length;

    const statusColor: Record<string, string> = {
        draft: 'badge-draft',
        analyzing: 'badge-analyzing',
        completed: 'badge-completed',
        failed: 'badge-failed',
    };

    return (
        <div style={{ display: 'flex', minHeight: '100vh' }}>
            {/* Sidebar */}
            <aside style={{
                width: '260px', padding: '24px', borderRight: '1px solid rgba(148,163,184,0.08)',
                background: 'rgba(15, 23, 42, 0.6)', display: 'flex', flexDirection: 'column',
            }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '40px' }}>
                    <div style={{
                        width: '40px', height: '40px', borderRadius: '12px',
                        background: 'linear-gradient(135deg, #10b981, #06b6d4)',
                        display: 'flex', alignItems: 'center', justifyContent: 'center',
                        fontSize: '16px', fontWeight: 800, color: 'white',
                    }}>P</div>
                    <span style={{ fontWeight: 700, color: '#e2e8f0' }}>Promp<span style={{ color: '#34d399' }}>pr</span></span>
                </div>

                <nav style={{ display: 'flex', flexDirection: 'column', gap: '4px', flex: 1 }}>
                    {[
                        { label: '📊 Dashboard', path: '/dashboard', active: true },
                        { label: '💡 New Startup Idea', path: '/opportunities/new', active: false },
                        { label: '📈 Validation Reports', path: '/reports', active: false },
                    ].map((item) => (
                        <button key={item.path} onClick={() => router.push(item.path)} style={{
                            display: 'flex', alignItems: 'center', gap: '10px', padding: '12px 16px',
                            borderRadius: '12px', border: 'none', cursor: 'pointer', fontSize: '0.95rem',
                            fontWeight: item.active ? 600 : 400, textAlign: 'left',
                            background: item.active ? 'rgba(16, 185, 129, 0.15)' : 'transparent',
                            color: item.active ? '#34d399' : '#94a3b8',
                            transition: 'all 0.2s',
                        }}>
                            {item.label}
                        </button>
                    ))}
                </nav>

                <div style={{ borderTop: '1px solid rgba(148,163,184,0.08)', paddingTop: '16px' }}>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '12px' }}>
                        <div style={{
                            width: '36px', height: '36px', borderRadius: '10px',
                            background: 'linear-gradient(135deg, #10b981, #06b6d4)',
                            display: 'flex', alignItems: 'center', justifyContent: 'center',
                            fontSize: '14px', fontWeight: 700, color: 'white',
                        }}>🛡️</div>
                        <div>
                            <div style={{ fontSize: '0.85rem', fontWeight: 600, color: '#e2e8f0' }}>Admin Account</div>
                            <div style={{ fontSize: '0.75rem', color: '#64748b' }}>{user?.email || 'admin@promppr.com'}</div>
                        </div>
                    </div>
                    <button onClick={handleLogout} style={{
                        width: '100%', padding: '8px', borderRadius: '8px', border: '1px solid rgba(244,63,94,0.3)',
                        background: 'rgba(244, 63, 94, 0.1)', color: '#fb7185', cursor: 'pointer',
                        fontSize: '0.85rem', fontWeight: 500,
                    }}>Sign Out</button>
                </div>
            </aside>

            {/* Main Content */}
            <main style={{ flex: 1, padding: '32px', overflowY: 'auto' }}>
                <div style={{ maxWidth: '1200px', margin: '0 auto' }}>
                    {/* Header */}
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '32px' }}>
                        <div>
                            <h1 style={{ fontSize: '1.8rem', fontWeight: 700, marginBottom: '4px' }}>
                                Startup Market Validation Engine
                            </h1>
                            <p style={{ color: '#94a3b8' }}>Manually scan and validate your startup ideas and market signals.</p>
                        </div>
                        <button className="btn-glow" onClick={() => router.push('/opportunities/new')}>
                            + New Validation Scan
                        </button>
                    </div>

                    {/* Stats Grid */}
                    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: '16px', marginBottom: '32px' }}>
                        <div className="stat-card blue animate-fade-in">
                            <div style={{ fontSize: '0.85rem', color: '#94a3b8', marginBottom: '8px' }}>Total Startup Ideas</div>
                            <div style={{ fontSize: '2rem', fontWeight: 800, color: '#60a5fa' }}>{totalOpp}</div>
                        </div>
                        <div className="stat-card emerald animate-fade-in delay-1">
                            <div style={{ fontSize: '0.85rem', color: '#94a3b8', marginBottom: '8px' }}>Completed Scans</div>
                            <div style={{ fontSize: '2rem', fontWeight: 800, color: '#34d399' }}>{completedScans.length}</div>
                        </div>
                        <div className="stat-card amber animate-fade-in delay-2">
                            <div style={{ fontSize: '0.85rem', color: '#94a3b8', marginBottom: '8px' }}>Pending Validation</div>
                            <div style={{ fontSize: '2rem', fontWeight: 800, color: '#fbbf24' }}>{totalOpp - completedScans.length}</div>
                        </div>
                    </div>

                    {/* Validation List */}
                    <div className="glass-card" style={{ padding: '24px' }}>
                        <h2 style={{ fontSize: '1.2rem', fontWeight: 700, marginBottom: '20px' }}>Your Checked Opportunities</h2>
                        {loading ? (
                            <div className="loading-pulse" style={{ textAlign: 'center', padding: '40px', color: '#94a3b8' }}>
                                Loading data...
                            </div>
                        ) : opportunities.length === 0 ? (
                            <div style={{ textAlign: 'center', padding: '60px 20px' }}>
                                <div style={{ fontSize: '3rem', marginBottom: '16px' }}>🧪</div>
                                <h3 style={{ fontSize: '1.1rem', fontWeight: 600, marginBottom: '8px', color: '#e2e8f0' }}>
                                    No startups validated yet
                                </h3>
                                <p style={{ color: '#94a3b8', marginBottom: '20px' }}>
                                    Add your first startup idea to manually trigger a validation and scout the market.
                                </p>
                                <button className="btn-glow" onClick={() => router.push('/opportunities/new')}>
                                    New Validation Scan
                                </button>
                            </div>
                        ) : (
                            <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
                                {opportunities.map((opp) => (
                                    <div key={opp.id} style={{
                                        display: 'flex', alignItems: 'center', justifyContent: 'space-between',
                                        padding: '16px 20px', borderRadius: '12px',
                                        background: 'rgba(15, 23, 42, 0.5)',
                                        border: '1px solid rgba(148, 163, 184, 0.06)',
                                        transition: 'all 0.2s',
                                    }}>
                                        <div style={{ flex: 1 }}>
                                            <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '4px' }}>
                                                <span style={{ fontWeight: 600, color: '#e2e8f0' }}>{opp.description?.substring(0, 30)}...</span>
                                                <span className={`badge ${statusColor[opp.status]}`}>{opp.status}</span>
                                            </div>
                                            <div style={{ fontSize: '0.85rem', color: '#64748b' }}>
                                                {opp.industry || 'General'} • {new Date(opp.created_at).toLocaleDateString()}
                                            </div>
                                        </div>
                                        <div style={{ display: 'flex', gap: '8px' }}>
                                            {opp.status === 'draft' && (
                                                <button className="btn-glow" style={{ padding: '8px 20px', fontSize: '0.85rem' }}
                                                    onClick={() => handleRunScan(opp.id)}
                                                    disabled={runningId === opp.id}>
                                                    {runningId === opp.id ? '⏳ Scanning...' : '▶ Run Market Scan'}
                                                </button>
                                            )}
                                            {opp.status === 'completed' && (
                                                <button className="btn-secondary" style={{ padding: '8px 20px', fontSize: '0.85rem' }}
                                                    onClick={() => router.push(`/reports/${opp.id}`)}>
                                                    📄 View Results
                                                </button>
                                            )}
                                            <button onClick={() => handleDelete(opp.id)} style={{
                                                padding: '8px 12px', borderRadius: '8px', border: '1px solid rgba(244,63,94,0.2)',
                                                background: 'transparent', color: '#fb7185', cursor: 'pointer', fontSize: '0.85rem',
                                            }}>🗑</button>
                                        </div>
                                    </div>
                                ))}
                            </div>
                        )}
                    </div>
                </div>
            </main>
        </div>
    );
}
