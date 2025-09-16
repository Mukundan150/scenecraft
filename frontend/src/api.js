import axios from "axios";

const api = axios.create({
    baseURL: "http://localhost:5000",
    withCredentials: true,
});

function getCsrfToken() {
    const match = document.cookie.match(/csrf_access_token=([^;]+)/);
    return match ? decodeURIComponent(match[1]) : null;
}

api.interceptors.request.use(config => {
    if(["post", "put", "delete", "patch"].includes(config.method)) {
        const csrf = getCsrfToken();
        if (csrf) config.headers["X-CSRFToken"] = csrf;
    }
    return config;
});

export default api;