/**
 * ProductsByCategoryChart Component
 * 
 * Gráfico de barras para mostrar productos por categoría.
 */

import React from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Bar } from 'react-chartjs-2';

// Registrar componentes de Chart.js
ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
);

const ProductsByCategoryChart = ({ data }) => {
  // Generar colores dinámicos
  const generateColors = (count) => {
    const colors = [
      'rgba(255, 99, 132, 0.7)',
      'rgba(54, 162, 235, 0.7)',
      'rgba(255, 206, 86, 0.7)',
      'rgba(75, 192, 192, 0.7)',
      'rgba(153, 102, 255, 0.7)',
      'rgba(255, 159, 64, 0.7)',
      'rgba(199, 199, 199, 0.7)',
    ];
    
    return Array(count).fill(0).map((_, i) => colors[i % colors.length]);
  };

  const chartData = {
    labels: data.map(item => item.category),
    datasets: [
      {
        label: 'Número de Productos',
        data: data.map(item => item.count),
        backgroundColor: generateColors(data.length),
        borderColor: generateColors(data.length).map(color => 
          color.replace('0.7', '1')
        ),
        borderWidth: 2,
      },
    ],
  };

  const options = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        display: false,
      },
      title: {
        display: true,
        text: 'Productos por Categoría',
        font: {
          size: 16,
          weight: 'bold',
        },
      },
      tooltip: {
        callbacks: {
          afterLabel: function(context) {
            const dataIndex = context.dataIndex;
            const totalValue = data[dataIndex].total_value;
            return 'Valor total: ' + new Intl.NumberFormat('es-MX', {
              style: 'currency',
              currency: 'MXN'
            }).format(totalValue);
          }
        }
      }
    },
    scales: {
      y: {
        beginAtZero: true,
        ticks: {
          precision: 0,
        }
      }
    }
  };

  return (
    <div className="chart-wrapper">
      <Bar data={chartData} options={options} />
    </div>
  );
};

export default ProductsByCategoryChart;
