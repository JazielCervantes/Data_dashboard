/**
 * Servicio API
 * 
 * Maneja todas las peticiones HTTP al backend Django.
 */

import axios from 'axios';
import { API_ENDPOINTS } from '../config';

// Configurar axios
const api = axios.create({
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Interceptor para manejo de errores
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error);
    return Promise.reject(error);
  }
);

/**
 * Servicio para operaciones con categorías
 */
export const categoryService = {
  getAll: async (params = {}) => {
    const response = await api.get(API_ENDPOINTS.categories, { params });
    return response.data;
  },
  
  getById: async (id) => {
    const response = await api.get(`${API_ENDPOINTS.categories}${id}/`);
    return response.data;
  },
  
  create: async (data) => {
    const response = await api.post(API_ENDPOINTS.categories, data);
    return response.data;
  },
  
  update: async (id, data) => {
    const response = await api.put(`${API_ENDPOINTS.categories}${id}/`, data);
    return response.data;
  },
  
  delete: async (id) => {
    const response = await api.delete(`${API_ENDPOINTS.categories}${id}/`);
    return response.data;
  },
};

/**
 * Servicio para operaciones con productos
 */
export const productService = {
  getAll: async (params = {}) => {
    const response = await api.get(API_ENDPOINTS.products, { params });
    return response.data;
  },
  
  getById: async (id) => {
    const response = await api.get(`${API_ENDPOINTS.products}${id}/`);
    return response.data;
  },
  
  create: async (data) => {
    const response = await api.post(API_ENDPOINTS.products, data);
    return response.data;
  },
  
  update: async (id, data) => {
    const response = await api.put(`${API_ENDPOINTS.products}${id}/`, data);
    return response.data;
  },
  
  delete: async (id) => {
    const response = await api.delete(`${API_ENDPOINTS.products}${id}/`);
    return response.data;
  },
  
  getLowStock: async (threshold = 10) => {
    const response = await api.get(API_ENDPOINTS.productsLowStock, {
      params: { threshold }
    });
    return response.data;
  },
};

/**
 * Servicio para operaciones con ventas
 */
export const saleService = {
  getAll: async (params = {}) => {
    const response = await api.get(API_ENDPOINTS.sales, { params });
    return response.data;
  },
  
  getById: async (id) => {
    const response = await api.get(`${API_ENDPOINTS.sales}${id}/`);
    return response.data;
  },
  
  create: async (data) => {
    const response = await api.post(API_ENDPOINTS.sales, data);
    return response.data;
  },
  
  getStats: async () => {
    const response = await api.get(API_ENDPOINTS.salesStats);
    return response.data;
  },
};

/**
 * Servicio para el dashboard
 */
export const dashboardService = {
  getStats: async () => {
    const response = await api.get(API_ENDPOINTS.dashboardStats);
    return response.data;
  },
  
  getSalesChart: async (days = 7) => {
    const response = await api.get(API_ENDPOINTS.dashboardSalesChart, {
      params: { days }
    });
    return response.data;
  },
  
  getProductsByCategory: async () => {
    const response = await api.get(API_ENDPOINTS.dashboardProductsByCategory);
    return response.data;
  },
};

export default api;
