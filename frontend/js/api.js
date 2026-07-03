const API_BASE = '';

async function apiRequest(endpoint, options = {}) {
    const token = localStorage.getItem('token');
    const headers = { 'Content-Type': 'application/json', ...options.headers };
    if (token) headers['Authorization'] = `Bearer ${token}`;

    const res = await fetch(`${API_BASE}${endpoint}`, { ...options, headers });
    if (res.status === 401) {
        localStorage.removeItem('token');
        window.location.href = 'login.html';
        return;
    }
    if (!res.ok) {
        const err = await res.json().catch(() => ({ detail: res.statusText }));
        throw new Error(err.detail || 'Error en la solicitud');
    }
    return res.json();
}

async function apiLogin(username, password) {
    const formData = new URLSearchParams({ username, password });
    const res = await fetch(`${API_BASE}/token`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: formData,
    });
    if (!res.ok) {
        const err = await res.json().catch(() => ({ detail: res.statusText }));
        throw new Error(err.detail || 'Error al iniciar sesión');
    }
    return res.json();
}

async function apiRegister(username, password) {
    return apiRequest('/register', {
        method: 'POST',
        body: JSON.stringify({ username, password }),
    });
}
