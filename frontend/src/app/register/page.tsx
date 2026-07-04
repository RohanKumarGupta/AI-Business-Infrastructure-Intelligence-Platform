/**
 * Register Page
 * -------------
 * Create a new user account using email and password.
 */

'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { registerUser } from '@/lib/api';

export default function RegisterPage() {
    const router = useRouter();
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [error, setError] = useState('');
    const [success, setSuccess] = useState('');
    const [loading, setLoading] = useState(false);

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setError('');
        setSuccess('');
        setLoading(true);
        try {
            const data = await registerUser(email, password);
            setSuccess('Account successfully created. Redirecting to dashboard...');

            localStorage.setItem('token', data.access_token);
            localStorage.setItem('user', JSON.stringify(data.user));
            router.push('/dashboard');
        } catch (err: any) {
            setError(err.message || 'Registration failed');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div style={{
            minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center',
            position: 'relative', overflow: 'hidden',
        }}>
            <div style={{
                position: 'absolute', top: '10%', right: '20%', width: '400px', height: '400px',
                borderRadius: '50%', background: 'radial-gradient(circle, rgba(16,185,129,0.1) 0%, transparent 70%)',
                filter: 'blur(60px)',
            }} />
            <div style={{
                position: 'absolute', bottom: '10%', left: '20%', width: '350px', height: '350px',
                borderRadius: '50%', background: 'radial-gradient(circle, rgba(59,130,246,0.1) 0%, transparent 70%)',
                filter: 'blur(60px)',
            }} />

            <div className="glass-card animate-fade-in" style={{
                width: '100%', maxWidth: '440px', padding: '40px', position: 'relative', zIndex: 10,
            }}>
                <div style={{ textAlign: 'center', marginBottom: '32px' }}>
                    <div style={{
                        width: '56px', height: '56px', borderRadius: '16px',
                        background: 'linear-gradient(135deg, #10b981, #06b6d4)',
                        display: 'flex', alignItems: 'center', justifyContent: 'center',
                        fontSize: '24px', fontWeight: 800, color: 'white', margin: '0 auto 16px',
                    }}>🛡️</div>
                    <h1 style={{ fontSize: '1.6rem', fontWeight: 700, marginBottom: '8px' }}>Create an Account</h1>
                    <p style={{ color: '#94a3b8', fontSize: '0.95rem' }}>Sign up with email and password to start using Promppr.</p>
                </div>

                {error && (
                    <div style={{
                        padding: '12px 16px', borderRadius: '12px', marginBottom: '20px',
                        background: 'rgba(244, 63, 94, 0.1)', border: '1px solid rgba(244, 63, 94, 0.3)',
                        color: '#fb7185', fontSize: '0.9rem',
                    }}>{error}</div>
                )}

                {success && (
                    <div style={{
                        padding: '12px 16px', borderRadius: '12px', marginBottom: '20px',
                        background: 'rgba(16, 185, 129, 0.1)', border: '1px solid rgba(16, 185, 129, 0.3)',
                        color: '#34d399', fontSize: '0.9rem',
                    }}>{success}</div>
                )}

                <form onSubmit={handleSubmit}>
                    <div style={{ marginBottom: '20px' }}>
                        <label style={{ display: 'block', marginBottom: '8px', fontSize: '0.9rem', color: '#94a3b8', fontWeight: 500 }}>
                            Email
                        </label>
                        <input
                            type="email" className="input-field" placeholder="you@example.com"
                            value={email} onChange={(e) => setEmail(e.target.value)} required
                        />
                    </div>

                    <div style={{ marginBottom: '28px' }}>
                        <label style={{ display: 'block', marginBottom: '8px', fontSize: '0.9rem', color: '#94a3b8', fontWeight: 500 }}>
                            Password
                        </label>
                        <input
                            type="password" className="input-field" placeholder="Create a strong password"
                            value={password} onChange={(e) => setPassword(e.target.value)} required minLength={8}
                        />
                    </div>

                    <button type="submit" className="btn-glow" disabled={loading}
                        style={{ width: '100%', padding: '14px', fontSize: '1rem', opacity: loading ? 0.7 : 1 }}>
                        {loading ? 'Creating account...' : 'Create Account'}
                    </button>
                </form>

                <p style={{ textAlign: 'center', marginTop: '24px', color: '#94a3b8', fontSize: '0.9rem' }}>
                    Already have an account?{' '}
                    <a href="/login" style={{ color: '#60a5fa', textDecoration: 'none', fontWeight: 600 }}>
                        Login here.
                    </a>
                </p>
            </div>
        </div>
    );
}
