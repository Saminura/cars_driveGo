import axios from 'axios';
const api = axios.create({ baseURL: 'http://127.0.0.1:8000/api', timeout: 10000 });
export const getCars = (params = {}) => api.get('/cars/', { params }).then(r => r.data);
export const getCar = id => api.get(`/cars/${id}/`).then(r => r.data);
export const createBooking = data => api.post('/bookings/', data).then(r => r.data);
export default api;
