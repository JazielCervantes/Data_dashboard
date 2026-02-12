/**
 * Configuración de la API
 * 
 * Define la URL base y configuración para las peticiones al backend.
 */

export const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

export const API_ENDPOINTS = {
  // Categories
  categories: `${API_BASE_URL}/categories/`,
  
  // Products
  products: `${API_BASE_URL}/products/`,
  productsLowStock: `${API_BASE_URL}/products/low_stock/`,
  
  // Sales
  sales: `${API_BASE_URL}/sales/`,
  salesStats: `${API_BASE_URL}/sales/stats/`,
  
  // Dashboard
  dashboardStats: `${API_BASE_URL}/dashboard/stats/`,
  dashboardSalesChart: `${API_BASE_URL}/dashboard/sales_chart/`,
  dashboardProductsByCategory: `${API_BASE_URL}/dashboard/products_by_category/`,
};

export default API_BASE_URL;
