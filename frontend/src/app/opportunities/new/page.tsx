/**
 * Create New Opportunity Page
 * ----------------------------
 * Form to register a new startup idea for validation scanning.
 */

'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { createOpportunity } from '@/lib/api';

const INDUSTRIES = [
    'Technology', 'Healthcare', 'Fintech', 'E-Commerce',
    'Education', 'Real Estate', 'SaaS', 'AI/ML',
    'Sustainability', 'Logistics', 'Media', 'Other',
];

export default function NewOpportunityPage() {
    const router = useRouter();
    const [name, setName] = useState('');
    const [description, setDescription] = useState('');
    const [industry, setIndustry] = useState('Technology');
    const [error, setError] = useState('');
    const [loading, setLoading] = useState(false);

    useEffect(() => {
        const token = localStorage.getItem('token');
        if (!token) router.push('/login');
    }, [router]);

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setError('');
        setLoading(true);
        try {
            await createOpportunity({ name, description, industry });
            router.push('/dashboard');
        } catch (err: any) {
            setError(err.message || 'Failed to add opportunity');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div style={{ minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <div style={{
                position: 'absolute', top: '20%', left: '30%', width: '400px', height: '400px',
                borderRadius: '50%', background: 'radial-gradient(circle, rgba(16,185,129,0.08) 0%, transparent 70%)',
                filter: 'blur(60px)',
            }} />

            <div className="glass-card animate-fade-in" style={{ width: '100%', maxWidth: '560px', padding: '40px' }}>
                <button onClick={() => router.push('/dashboard')} style={{
                    background: 'none', border: 'none', color: '#34d399', cursor: 'pointer',
                    fontSize: '0.9rem', marginBottom: '24px', display: 'flex', alignItems: 'center', gap: '6px',
                }}>← Back to Dashboard</button>

                <h1 style={{ fontSize: '1.6rem', fontWeight: 700, marginBottom: '8px' }}>
                    New Startup Opportunity
                </h1>
                <p style={{ color: '#94a3b8', marginBottom: '32px', fontSize: '0.95rem' }}>
                    Enter the details of the startup idea you wish to manually scan and validate against the market.
                </p>

                {error && (
                    <div style={{
                        padding: '12px 16px', borderRadius: '12px', marginBottom: '20px',
                        background: 'rgba(244, 63, 94, 0.1)', border: '1px solid rgba(244, 63, 94, 0.3)',
                        color: '#fb7185', fontSize: '0.9rem',
                    }}>{error}</div>
                )}

                <form onSubmit={handleSubmit}>
                    <div style={{ marginBottom: '20px' }}>
                        <label style={{ display: 'block', marginBottom: '8px', fontSize: '0.9rem', color: '#94a3b8', fontWeight: 500 }}>
                            Startup / Idea Name *
                        </label>
                        <input type="text" className="input-field"
                            placeholder="e.g. NextGen Web Toolkit"
                            value={name} onChange={(e) => setName(e.target.value)} required />
                    </div>

                    <div style={{ marginBottom: '20px' }}>
                        <label style={{ display: 'block', marginBottom: '8px', fontSize: '0.9rem', color: '#94a3b8', fontWeight: 500 }}>
                            Target Industry *
                        </label>
                        <select className="input-field" value={industry}
                            onChange={(e) => setIndustry(e.target.value)}
                            style={{ cursor: 'pointer' }}>
                            {INDUSTRIES.map((ind) => (
                                <option key={ind} value={ind} style={{ background: '#1e293b' }}>{ind}</option>
                            ))}
                        </select>
                    </div>

                    <div style={{ marginBottom: '32px' }}>
                        <label style={{ display: 'block', marginBottom: '8px', fontSize: '0.9rem', color: '#94a3b8', fontWeight: 500 }}>
                            Core Description
                        </label>
                        <textarea className="input-field" rows={4}
                            placeholder="Describe the core problem, solution, and business model you want to validate..."
                            value={description} onChange={(e) => setDescription(e.target.value)}
                            style={{ resize: 'vertical', minHeight: '100px' }} />
                    </div>

                    <button type="submit" className="btn-glow" disabled={loading}
                        style={{ width: '100%', padding: '14px', fontSize: '1rem', opacity: loading ? 0.7 : 1 }}>
                        {loading ? 'Adding...' : '🧪 Add for Validation Scan'}
                    </button>
                </form>
            </div>
        </div>
    );
}
