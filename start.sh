#!/bin/bash

echo "========================================"
echo " Data Dashboard - Inicio Rápido"
echo "========================================"
echo ""

# Verificar si existe el entorno virtual
if [ ! -d "backend/venv" ]; then
    echo "[ERROR] Entorno virtual no encontrado."
    echo "Por favor ejecuta primero:"
    echo "  python3 -m venv backend/venv"
    echo "  source backend/venv/bin/activate"
    echo "  pip install -r backend/requirements.txt"
    exit 1
fi

# Función para limpiar procesos al salir
cleanup() {
    echo ""
    echo "Deteniendo servicios..."
    kill $BACKEND_PID $FRONTEND_PID 2>/dev/null
    exit 0
}

trap cleanup INT TERM

echo "[1/2] Iniciando Backend Django..."
cd backend
source venv/bin/activate
python manage.py runserver > /dev/null 2>&1 &
BACKEND_PID=$!
cd ..
sleep 3

echo "[2/2] Iniciando Frontend React..."
cd frontend
npm start > /dev/null 2>&1 &
FRONTEND_PID=$!
cd ..

echo ""
echo "✓ Servicios iniciados!"
echo ""
echo "Backend:  http://localhost:8000"
echo "Frontend: http://localhost:3000"
echo "Admin:    http://localhost:8000/admin"
echo ""
echo "Presiona Ctrl+C para detener los servicios..."
echo ""

# Esperar indefinidamente
wait
