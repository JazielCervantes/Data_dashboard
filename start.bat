@echo off
echo ========================================
echo  Data Dashboard - Inicio Rapido
echo ========================================
echo.

REM Verificar si existe el entorno virtual
if not exist "backend\venv" (
    echo [ERROR] Entorno virtual no encontrado.
    echo Por favor ejecuta primero: python -m venv backend\venv
    echo Y luego: backend\venv\Scripts\activate
    echo Y finalmente: pip install -r backend\requirements.txt
    pause
    exit /b 1
)

echo [1/3] Iniciando Backend Django...
start "Django Backend" cmd /k "cd backend && venv\Scripts\activate && python manage.py runserver"
timeout /t 3 /nobreak > nul

echo [2/3] Iniciando Frontend React...
start "React Frontend" cmd /k "cd frontend && npm start"

echo [3/3] Servicios iniciados!
echo.
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo Admin: http://localhost:8000/admin
echo.
echo Presiona cualquier tecla para salir...
pause > nul
