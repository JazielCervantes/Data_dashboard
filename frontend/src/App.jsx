/**
 * App Component
 * 
 * Componente raíz de la aplicación React.
 */

import React from 'react';
import Dashboard from './components/Dashboard';
import './App.css';

function App() {
  return (
    <div className="App">
      <Dashboard />
    </div>
  );
}

export default App;
