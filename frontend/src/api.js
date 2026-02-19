import axios from 'axios';

// 1. Create a base URL so we don't type it every time
const api = axios.create({
  baseURL: 'http://localhost:8000/api/v1',
});

// 2. Automatically add the JWT Token to every request
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

export default api;