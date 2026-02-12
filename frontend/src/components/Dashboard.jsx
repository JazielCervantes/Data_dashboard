/**
 * Dashboard Component
 * 
 * Componente principal que muestra las estadísticas y gráficos del dashboard.
 */

import React, { useState, useEffect } from 'react';
import { dashboardService } from '../services/api';
import StatsCards from './StatsCards';
import SalesChart from './SalesChart';
import ProductsByCategoryChart from './ProductsByCategoryChart';
import RecentSales from './RecentSales';
import './Dashboard.css';

const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [salesChartData, setSalesChartData] = useState([]);
  const [productsByCategoryData, setProductsByCategoryData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      setLoading(true);
      setError(null);

      // Cargar todas las estadísticas en paralelo
      const [statsData, salesChart, productsCategory] = await Promise.all([
        dashboardService.getStats(),
        dashboardService.getSalesChart(7),
        dashboardService.getProductsByCategory(),
      ]);

      setStats(statsData);
      setSalesChartData(salesChart);
      setProductsByCategoryData(productsCategory);
    } catch (err) {
      console.error('Error cargando datos del dashboard:', err);
      setError('Error al cargar los datos. Por favor, verifica que el backend esté funcionando.');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="dashboard">
        <div className="loading-container">
          <div className="spinner"></div>
          <p>Cargando datos del dashboard...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="dashboard">
        <div className="error-container">
          <h3>⚠️ Error</h3>
          <p>{error}</p>
          <button onClick={loadDashboardData} className="btn btn-primary">
            Reintentar
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <h1>📊 Dashboard de Datos</h1>
        <p>Sistema de visualización y gestión de datos empresariales</p>
      </header>

      {stats && (
        <>
          {/* Tarjetas de estadísticas */}
          <StatsCards stats={stats} />

          {/* Gráficos */}
          <div className="charts-grid">
            <div className="chart-container">
              <SalesChart data={salesChartData} />
            </div>
            <div className="chart-container">
              <ProductsByCategoryChart data={productsByCategoryData} />
            </div>
          </div>

          {/* Ventas recientes */}
          <div className="recent-sales-container">
            <RecentSales sales={stats.recent_sales} />
          </div>
        </>
      )}

      <footer className="dashboard-footer">
        <p>Dashboard desarrollado con Django + React | {new Date().getFullYear()}</p>
      </footer>
    </div>
  );
};

export default Dashboard;
