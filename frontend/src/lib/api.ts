/**
 * API Client
 * -----------
 * Centralized fetch wrapper with JWT authentication.
 * All API calls go through this module.
 */

const API_BASE = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

/**
 * Get the stored JWT token.
 */
function getToken(): string | null {
    if (typeof window === 'undefined') return null;
    return localStorage.getItem('token');
}

/**
 * Make an authenticated API request.
 */
async function apiRequest<T>(
    endpoint: string,
    options: RequestInit = {}
): Promise<T> {
    const token = getToken();
    const headers: Record<string, string> = {
        'Content-Type': 'application/json',
        ...((options.headers as Record<string, string>) || {}),
    };

    if (token) {
        headers['Authorization'] = `Bearer ${token}`;
    }

    const response = await fetch(`${API_BASE}${endpoint}`, {
        ...options,
        headers,
    });

    if (!response.ok) {
        const error = await response.json().catch(() => ({ detail: 'Request failed' }));
        throw new Error(error.detail || `HTTP ${response.status}`);
    }

    // Handle 204 No Content
    if (response.status === 204) return {} as T;

    return response.json();
}

// ── Auth API ─────────────────────────────────────────────────

export async function loginUser(email: string, password: string) {
    return apiRequest<{
        access_token: string;
        token_type: string;
        user: { id: number; email: string; full_name: string; role: string };
    }>('/auth/login', {
        method: 'POST',
        body: JSON.stringify({ email, password }),
    });
}

export async function setupAdmin(email: string, password: string) {
    return apiRequest<{
        id: number; email: string; role: string; is_active: boolean; created_at: string;
    }>('/auth/setup-admin', {
        method: 'POST',
        body: JSON.stringify({ email, password }),
    });
}

export async function registerUser(email: string, password: string) {
    return apiRequest<{
        access_token: string;
        token_type: string;
        user: { id: number; email: string; full_name: string; role: string };
    }>('/auth/register', {
        method: 'POST',
        body: JSON.stringify({ email, password }),
    });
}

export async function getCurrentUser() {
    return apiRequest<{
        id: number; email: string; full_name: string; role: string;
    }>('/auth/me');
}

// ── Opportunities API ────────────────────────────────────────

export async function listOpportunities() {
    return apiRequest<import('./types').Opportunity[]>('/opportunities/');
}

export async function createOpportunity(data: {
    name: string; description?: string; industry?: string;
}) {
    return apiRequest<import('./types').Opportunity>('/opportunities/', {
        method: 'POST',
        body: JSON.stringify(data),
    });
}

export async function getOpportunity(id: number) {
    return apiRequest<import('./types').Opportunity>(`/opportunities/${id}`);
}

export async function deleteOpportunity(id: number) {
    return apiRequest<void>(`/opportunities/${id}`, { method: 'DELETE' });
}

// ── Validation Scans API ─────────────────────────────────────

export async function runValidationScan(opportunityId: number) {
    return apiRequest<{
        message: string; task_id: string; status: string;
    }>(`/scans/run/${opportunityId}`, { method: 'POST' });
}

export async function getScanStatus(taskId: string) {
    return apiRequest<{ task_id: string; status: string; result: any }>(
        `/scans/status/${taskId}`
    );
}

// ── Reports API ──────────────────────────────────────────────

export async function listReports() {
    return apiRequest<any[]>('/reports/');
}

export async function getReport(opportunityId: number) {
    return apiRequest<any>(`/reports/${opportunityId}`);
}
