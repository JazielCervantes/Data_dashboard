# 📊 Data Dashboard - Django + React

> Dashboard profesional de visualización de datos construido con Django REST Framework y React 18

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-4.2+-green.svg)](https://www.djangoproject.com/)
[![React](https://img.shields.io/badge/React-18.2+-61DAFB.svg)](https://reactjs.org/)
[![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange.svg)](https://www.mysql.com/)

## 🚀 Características

- **Backend RESTful API** con Django REST Framework
- **Frontend moderno** con React 18 y Hooks
- **Base de datos MySQL** con modelos relacionales
- **Arquitectura MVC** bien estructurada
- **Visualización de datos** con gráficos interactivos
- **CORS configurado** para desarrollo y producción
- **Documentación completa** para desarrollo profesional

## 📋 Tabla de Contenidos

- [Requisitos Previos](#requisitos-previos)
- [Instalación](#instalación)
- [Configuración](#configuración)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Uso](#uso)
- [API Endpoints](#api-endpoints)
- [Características Técnicas](#características-técnicas)
- [Contribuir](#contribuir)
- [Licencia](#licencia)

## 🛠 Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

- **Python 3.10+** - [Descargar](https://www.python.org/downloads/)
- **Node.js 18+** y npm - [Descargar](https://nodejs.org/)
- **MySQL 8.0+** - [Descargar](https://dev.mysql.com/downloads/)
- **Git** - [Descargar](https://git-scm.com/)

## 📦 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/JazielCervantes/Data_dashboard.git
cd Data_dashboard
```

### 2. Configurar el Backend (Django)

```bash
cd backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En macOS/Linux:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### 3. Configurar la Base de Datos MySQL

```bash
# Iniciar sesión en MySQL
mysql -u root -p

# Crear la base de datos
CREATE DATABASE dashboard_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

# Crear usuario (opcional pero recomendado)
CREATE USER 'dashboard_user'@'localhost' IDENTIFIED BY 'tu_password_seguro';
GRANT ALL PRIVILEGES ON dashboard_db.* TO 'dashboard_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### 4. Configurar variables de entorno

Crea un archivo `.env` en la carpeta `backend/`:

```env
SECRET_KEY=tu-clave-secreta-muy-segura-aqui
DEBUG=True
DB_NAME=dashboard_db
DB_USER=dashboard_user
DB_PASSWORD=tu_password_seguro
DB_HOST=localhost
DB_PORT=3306
```

### 5. Realizar migraciones

```bash
# Desde la carpeta backend/
python manage.py makemigrations
python manage.py migrate

# Crear superusuario (opcional)
python manage.py createsuperuser

# Cargar datos de ejemplo (opcional)
python manage.py loaddata initial_data.json
```

### 6. Configurar el Frontend (React)

```bash
cd ../frontend

# Instalar dependencias
npm install
```

## ⚙️ Configuración

### Backend (Django)

El archivo `backend/dashboard_backend/settings.py` incluye:

- Configuración de MySQL
- CORS headers habilitado
- Django REST Framework
- Autenticación JWT (opcional)
- Configuración de archivos estáticos

### Frontend (React)

El archivo `frontend/src/config.js` contiene:

```javascript
export const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';
```

## 🏗 Estructura del Proyecto

```
data-dashboard/
├── backend/                    # Aplicación Django
│   ├── api/                   # App principal de la API
│   │   ├── models.py         # Modelos de datos
│   │   ├── serializers.py    # Serializadores DRF
│   │   ├── views.py          # Vistas/Controladores
│   │   ├── urls.py           # Rutas de la API
│   │   └── migrations/       # Migraciones de BD
│   ├── dashboard_backend/     # Configuración del proyecto
│   │   ├── settings.py       # Configuración general
│   │   ├── urls.py           # URLs principales
│   │   └── wsgi.py           # Configuración WSGI
│   ├── manage.py              # CLI de Django
│   └── requirements.txt       # Dependencias Python
│
├── frontend/                   # Aplicación React
│   ├── public/                # Archivos estáticos
│   ├── src/
│   │   ├── components/       # Componentes React
│   │   │   ├── Dashboard.jsx # Componente principal
│   │   │   ├── Charts/       # Componentes de gráficos
│   │   │   └── Tables/       # Componentes de tablas
│   │   ├── services/         # Servicios API
│   │   ├── utils/            # Utilidades
│   │   ├── App.jsx           # Componente raíz
│   │   └── index.js          # Punto de entrada
│   ├── package.json          # Dependencias Node
│   └── README.md             # Documentación Frontend
│
├── docs/                      # Documentación adicional
│   ├── API.md                # Documentación de la API
│   ├── DATABASE.md           # Esquema de base de datos
│   └── DEPLOYMENT.md         # Guía de despliegue
│
└── README.md                  # Este archivo
```

## 🎯 Uso

### Iniciar el Backend

```bash
cd backend
python manage.py runserver
```

La API estará disponible en: `http://localhost:8000`

### Iniciar el Frontend

```bash
cd frontend
npm start
```

La aplicación estará disponible en: `http://localhost:3000`

## 🔌 API Endpoints

### Productos

- `GET /api/products/` - Listar todos los productos
- `POST /api/products/` - Crear nuevo producto
- `GET /api/products/{id}/` - Obtener producto específico
- `PUT /api/products/{id}/` - Actualizar producto
- `DELETE /api/products/{id}/` - Eliminar producto

### Ventas

- `GET /api/sales/` - Listar todas las ventas
- `POST /api/sales/` - Registrar nueva venta
- `GET /api/sales/{id}/` - Obtener venta específica
- `GET /api/sales/stats/` - Estadísticas de ventas

### Categorías

- `GET /api/categories/` - Listar categorías
- `POST /api/categories/` - Crear categoría

### Dashboard

- `GET /api/dashboard/stats/` - Estadísticas generales
- `GET /api/dashboard/charts/` - Datos para gráficos

## 💡 Características Técnicas

### Backend (Django)

- **Arquitectura**: MVC (Model-View-Controller)
- **ORM**: Django ORM para consultas a MySQL
- **Serialización**: Django REST Framework
- **Autenticación**: JWT (JSON Web Tokens)
- **Validación**: Validadores personalizados
- **Paginación**: Paginación automática de resultados

### Frontend (React)

- **Versión**: React 18.2
- **State Management**: React Hooks (useState, useEffect)
- **HTTP Client**: Axios
- **Gráficos**: Chart.js / Recharts
- **Estilos**: CSS Modules / Styled Components
- **Routing**: React Router v6

### Base de Datos

- **Motor**: MySQL 8.0
- **Charset**: utf8mb4 (soporte completo Unicode)
- **Índices**: Optimizados para consultas frecuentes
- **Relaciones**: Claves foráneas con integridad referencial

## 🧪 Testing

### Backend

```bash
cd backend
python manage.py test
```

### Frontend

```bash
cd frontend
npm test
```

## 📊 Modelos de Datos

### Category (Categoría)

```python
- id: AutoField
- name: CharField(max_length=100)
- description: TextField
- created_at: DateTimeField
```

### Product (Producto)

```python
- id: AutoField
- name: CharField(max_length=200)
- category: ForeignKey(Category)
- price: DecimalField
- stock: IntegerField
- created_at: DateTimeField
- updated_at: DateTimeField
```

### Sale (Venta)

```python
- id: AutoField
- product: ForeignKey(Product)
- quantity: IntegerField
- total: DecimalField
- sale_date: DateTimeField
```

## 🚀 Despliegue

### Producción

1. **Backend**: Usar Gunicorn + Nginx
2. **Frontend**: Build de producción con `npm run build`
3. **Base de datos**: MySQL en servidor dedicado
4. **Hosting sugerido**: 
   - Backend: Heroku, Railway, DigitalOcean
   - Frontend: Vercel, Netlify
   - BD: PlanetScale, AWS RDS


## 🤝 Contribuir

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add: nueva característica'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Notas de Desarrollo

- El proyecto usa Python 3.10+ con type hints
- Se siguen las convenciones PEP 8 para Python
- Se usan ESLint y Prettier para JavaScript
- Commits semánticos recomendados

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.

## 👤 Autor

**Jaziel Cervantes**

- GitHub: [@JazielCervantes](https://github.com/JazielCervantes)
- Email: jazielcas18@gmail.com

## 🙏 Agradecimientos

- Django Documentation
- React Documentation
- Comunidad de desarrolladores

---

⭐️ Si este proyecto te fue útil, considera darle una estrella en GitHub
