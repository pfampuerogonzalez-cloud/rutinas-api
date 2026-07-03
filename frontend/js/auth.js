function requireAuth() {
    const token = localStorage.getItem('token');
    if (!token) window.location.href = 'login.html';
}

function logout() {
    localStorage.removeItem('token');
    window.location.href = 'login.html';
}

function getUsername() {
    return localStorage.getItem('username') || 'Usuario';
}

document.addEventListener('DOMContentLoaded', () => {
    const userEl = document.getElementById('user-name');
    if (userEl) userEl.textContent = getUsername();
});
