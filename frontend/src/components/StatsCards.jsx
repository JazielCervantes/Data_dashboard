/**
 * StatsCards Component
 * 
 * Muestra las tarjetas con estadísticas principales.
 */

import React from 'react';
import './StatsCards.css';

const StatsCards = ({ stats }) => {
  const formatCurrency = (value) => {
    return new Intl.NumberFormat('es-MX', {
      style: 'currency',
      currency: 'MXN',
    }).format(value);
  };

  const cards = [
    {
      title: 'Total de Productos',
      value: stats.total_products,
      icon: '📦',
      color: '#4CAF50',
    },
    {
      title: 'Categorías',
      value: stats.total_categories,
      icon: '🏷️',
      color: '#2196F3',
    },
    {
      title: 'Ventas Totales',
      value: formatCurrency(stats.total_sales),
      icon: '💰',
      color: '#FF9800',
    },
    {
      title: 'Número de Ventas',
      value: stats.total_sales_count,
      icon: '📈',
      color: '#9C27B0',
    },
    {
      title: 'Stock Bajo',
      value: stats.low_stock_products,
      icon: '⚠️',
      color: stats.low_stock_products > 0 ? '#F44336' : '#4CAF50',
    },
  ];

  return (
    <div className="stats-cards">
      {cards.map((card, index) => (
        <div 
          key={index} 
          className="stat-card"
          style={{ borderTop: `4px solid ${card.color}` }}
        >
          <div className="stat-icon" style={{ backgroundColor: `${card.color}20` }}>
            <span style={{ color: card.color }}>{card.icon}</span>
          </div>
          <div className="stat-content">
            <h3>{card.title}</h3>
            <p className="stat-value">{card.value}</p>
          </div>
        </div>
      ))}
    </div>
  );
};

export default StatsCards;
