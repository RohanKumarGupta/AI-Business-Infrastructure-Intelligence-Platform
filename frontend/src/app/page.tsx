/**
 * Landing Page
 * -------------
 * Hero section with login/register call-to-action.
 * Beautiful gradient design with animated elements.
 */

'use client';

import Link from 'next/link';

import { AuthRedirect } from '@/components/AuthRedirect';

export default function HomePage() {
    return (
        <div style={{ minHeight: '100vh', position: 'relative', overflow: 'hidden' }}>
            <AuthRedirect />
            {/* Background gradient orbs */}
            <div style={{
                position: 'absolute', top: '-20%', left: '-10%', width: '500px', height: '500px',
                borderRadius: '50%', background: 'radial-gradient(circle, rgba(59,130,246,0.15) 0%, transparent 70%)',
                filter: 'blur(60px)',
            }} />
            <div style={{
                position: 'absolute', bottom: '-20%', right: '-10%', width: '600px', height: '600px',
                borderRadius: '50%', background: 'radial-gradient(circle, rgba(139,92,246,0.12) 0%, transparent 70%)',
                filter: 'blur(60px)',
            }} />
            <div style={{
                position: 'absolute', top: '30%', right: '20%', width: '300px', height: '300px',
                borderRadius: '50%', background: 'radial-gradient(circle, rgba(16,185,129,0.1) 0%, transparent 70%)',
                filter: 'blur(50px)',
            }} />

            {/* Navigation */}
            <nav style={{
                display: 'flex', justifyContent: 'space-between', alignItems: 'center',
                padding: '20px 40px', position: 'relative', zIndex: 10,
            }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                    <div style={{
                        width: '40px', height: '40px', borderRadius: '12px',
                        background: 'linear-gradient(135deg, #3b82f6, #8b5cf6)',
                        display: 'flex', alignItems: 'center', justifyContent: 'center',
                        fontSize: '18px', fontWeight: 800, color: 'white',
                    }}>P</div>
                    <span style={{ fontSize: '1.2rem', fontWeight: 700, color: '#e2e8f0' }}>
                        Promp<span style={{ color: '#60a5fa' }}>pr</span>
                    </span>
                </div>
                <div style={{ display: 'flex', gap: '12px' }}>
                    <Link href="/login" className="btn-secondary">
                        Sign In
                    </Link>
                    <Link href="/register" className="btn-glow">
                        Get Started Free
                    </Link>
                </div>
            </nav>

            {/* Hero Section */}
            <main style={{
                maxWidth: '1100px', margin: '0 auto', padding: '80px 40px', textAlign: 'center',
                position: 'relative', zIndex: 10,
            }}>
                <div className="animate-fade-in">
                    <span style={{
                        display: 'inline-block', padding: '6px 16px', borderRadius: '9999px',
                        background: 'rgba(59, 130, 246, 0.15)', color: '#60a5fa',
                        fontSize: '0.85rem', fontWeight: 600, marginBottom: '24px',
                        border: '1px solid rgba(59, 130, 246, 0.3)',
                    }}>
                        🚀 Powered by 3 AI Agents
                    </span>
                </div>

                <h1 className="animate-fade-in delay-1" style={{
                    fontSize: 'clamp(2.5rem, 5vw, 4rem)', fontWeight: 800,
                    lineHeight: 1.1, marginBottom: '24px',
                }}>
                    <span className="gradient-text">Promppr — AI-Powered</span>
                    <br />
                    Business Intelligence
                </h1>

                <p className="animate-fade-in delay-2" style={{
                    fontSize: '1.2rem', color: '#94a3b8', maxWidth: '650px',
                    margin: '0 auto 40px', lineHeight: 1.6,
                }}>
                    Discover market opportunities, estimate infrastructure costs, and generate
                    comprehensive feasibility reports — all powered by intelligent AI agents.
                </p>

                <div className="animate-fade-in delay-3" style={{ display: 'flex', gap: '16px', justifyContent: 'center' }}>
                    <Link href="/register" className="btn-glow"
                        style={{ padding: '16px 36px', fontSize: '1.05rem' }}>
                        Start Free Analysis →
                    </Link>
                    <Link href="/login" className="btn-secondary"
                        style={{ padding: '16px 36px', fontSize: '1.05rem' }}>
                        View Demo
                    </Link>
                </div>

                {/* Feature cards */}
                <div className="animate-fade-in delay-4" style={{
                    display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))',
                    gap: '20px', marginTop: '80px',
                }}>
                    {[
                        { icon: '🔍', title: 'Market Scout Agent', desc: 'Analyzes trends, identifies problems, and generates startup ideas for your industry.', color: '#3b82f6' },
                        { icon: '💰', title: 'Cost Optimizer Agent', desc: 'Estimates cloud infrastructure costs with real pricing models and optimization tips.', color: '#10b981' },
                        { icon: '📊', title: 'Feasibility Agent', desc: 'Calculates TAM, ROI, risk scores, and generates comprehensive business reports.', color: '#8b5cf6' },
                    ].map((feature, i) => (
                        <div key={i} className="glass-card" style={{ padding: '32px', textAlign: 'left' }}>
                            <div style={{
                                width: '48px', height: '48px', borderRadius: '12px',
                                background: `${feature.color}20`, display: 'flex',
                                alignItems: 'center', justifyContent: 'center',
                                fontSize: '24px', marginBottom: '16px',
                            }}>{feature.icon}</div>
                            <h3 style={{ fontSize: '1.15rem', fontWeight: 700, marginBottom: '8px', color: '#f1f5f9' }}>
                                {feature.title}
                            </h3>
                            <p style={{ color: '#94a3b8', lineHeight: 1.6, fontSize: '0.95rem' }}>{feature.desc}</p>
                        </div>
                    ))}
                </div>
            </main>
        </div>
    );
}
