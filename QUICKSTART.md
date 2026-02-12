# ⚡ Guía de Inicio Rápido

¿Quieres ver el dashboard funcionando en 5 minutos? Sigue estos pasos:

## 📋 Pre-requisitos Mínimos

- Python 3.10+
- Node.js 18+
- MySQL 8.0+

## 🚀 Pasos Rápidos

### 1. Configurar MySQL (2 minutos)

```bash
# Acceder a MySQL
mysql -u root -p

# Copiar y pegar:
CREATE DATABASE dashboard_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'dashboard_user'@'localhost' IDENTIFIED BY 'password123';
GRANT ALL PRIVILEGES ON dashboard_db.* TO 'dashboard_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### 2. Backend - Django (2 minutos)

```bash
cd backend

# Crear entorno virtual
python -m venv venv

# Activar (Windows)
venv\Scripts\activate
# O (Mac/Linux)
source venv/bin/activate

# Instalar dependencias
pip install django djangorestframework mysqlclient django-cors-headers python-decouple

# Configurar .env
copy .env.example .env  # Windows
# o
cp .env.example .env    # Mac/Linux

# Editar .env con tus credenciales
# DB_PASSWORD=password123

# Migrar base de datos
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Iniciar servidor
python manage.py runserver
```

### 3. Frontend - React (1 minuto)

```bash
# En otra terminal
cd frontend

# Instalar dependencias
npm install

# Iniciar
npm start
```

## ✅ ¡Listo!

Abre tu navegador en:
- **Dashboard**: http://localhost:3000
- **API**: http://localhost:8000/api/
- **Admin**: http://localhost:8000/admin/

## 📊 Agregar Datos de Ejemplo

```bash
# En MySQL
mysql -u dashboard_user -p dashboard_db < database/sample_data.sql
```

O desde el Admin de Django (http://localhost:8000/admin/):
1. Inicia sesión
2. Agrega categorías
3. Agrega productos
4. Registra ventas
5. Regresa al dashboard para verlos

## 🎯 Próximos Pasos

- Lee la documentación completa: `docs/INSTALLATION.md`
- Explora la API: `docs/API.md`
- Revisa la arquitectura: `docs/ARCHITECTURE.md`

## 🐛 ¿Problemas?

1. **Error de MySQL**: Verifica credenciales en `.env`
2. **Puerto ocupado**: Cambia el puerto o detén el servicio
3. **Dependencias**: Asegúrate de tener las versiones correctas

## 📞 Ayuda

Revisa los logs de error y consulta la documentación detallada.

---

**Tiempo total**: ~5 minutos
**Dificultad**: Fácil
**Nivel**: Principiante/Intermedio
