/**
 * RecentSales Component
 * 
 * Tabla con las ventas más recientes.
 */

import React from 'react';
import './RecentSales.css';

const RecentSales = ({ sales }) => {
  const formatCurrency = (value) => {
    return new Intl.NumberFormat('es-MX', {
      style: 'currency',
      currency: 'MXN',
    }).format(value);
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('es-MX', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  if (!sales || sales.length === 0) {
    return (
      <div className="recent-sales">
        <h2>📋 Ventas Recientes</h2>
        <div className="no-data">
          <p>No hay ventas registradas todavía.</p>
        </div>
      </div>
    );
  }

  return (
    <div className="recent-sales">
      <h2>📋 Ventas Recientes</h2>
      <div className="table-responsive">
        <table className="sales-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Producto</th>
              <th>Cliente</th>
              <th>Cantidad</th>
              <th>Precio Unit.</th>
              <th>Total</th>
              <th>Fecha</th>
            </tr>
          </thead>
          <tbody>
            {sales.map((sale) => (
              <tr key={sale.id}>
                <td>#{sale.id}</td>
                <td>
                  <div className="product-cell">
                    <strong>{sale.product_name}</strong>
                    <span className="sku">{sale.product_sku}</span>
                  </div>
                </td>
                <td>{sale.customer_name || '-'}</td>
                <td className="text-center">
                  <span className="quantity-badge">{sale.quantity}</span>
                </td>
                <td>{formatCurrency(sale.unit_price)}</td>
                <td className="total-cell">
                  <strong>{formatCurrency(sale.total)}</strong>
                </td>
                <td className="date-cell">{formatDate(sale.sale_date)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default RecentSales;
