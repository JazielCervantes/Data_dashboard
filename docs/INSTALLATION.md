# 🚀 Guía de Instalación - Data Dashboard

Esta guía te llevará paso a paso en la instalación y configuración del proyecto.

## 📋 Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

### Windows
- **Python 3.10 o superior**: [Descargar](https://www.python.org/downloads/)
- **Node.js 18 o superior**: [Descargar](https://nodejs.org/)
- **MySQL 8.0**: [Descargar](https://dev.mysql.com/downloads/installer/)
- **Git**: [Descargar](https://git-scm.com/download/win)

### macOS
```bash
# Instalar Homebrew si no lo tienes
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Instalar dependencias
brew install python@3.10 node mysql git
```

### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3.10 python3-pip python3-venv nodejs npm mysql-server git
```

## 🔧 Instalación Paso a Paso

### Paso 1: Clonar o Descargar el Proyecto

```bash
# Si tienes el proyecto en GitHub
git clone https://github.com/JazielCervantes/Data_dashboard
cd Data_dashboard

# O descarga el ZIP y extráelo
```

### Paso 2: Configurar MySQL

#### 2.1 Iniciar MySQL

**Windows:**
```bash
# MySQL debería iniciarse automáticamente después de la instalación
# Verifica en Servicios de Windows
```

**macOS:**
```bash
brew services start mysql
```

**Linux:**
```bash
sudo systemctl start mysql
sudo systemctl enable mysql
```

#### 2.2 Crear la Base de Datos

```bash
# Acceder a MySQL
mysql -u root -p

# Si no configuraste password en la instalación, usa:
# mysql -u root

# Ejecutar el script de creación
source database/create_database.sql

# O copia y pega el contenido del archivo
```

O ejecuta manualmente:
```sql
CREATE DATABASE dashboard_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'dashboard_user'@'localhost' IDENTIFIED BY 'tu_password_seguro';
GRANT ALL PRIVILEGES ON dashboard_db.* TO 'dashboard_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### Paso 3: Configurar el Backend (Django)

```bash
# Navegar a la carpeta backend
cd backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# Windows (CMD):
venv\Scripts\activate
# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS/Linux:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

#### 3.1 Configurar Variables de Entorno

Crea un archivo `.env` en la carpeta `backend/`:

```bash
# Windows
copy .env.example .env

# macOS/Linux
cp .env.example .env
```

Edita el archivo `.env` con tus credenciales:

```env
SECRET_KEY=tu-clave-secreta-muy-segura-cambiala-aqui
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=dashboard_db
DB_USER=dashboard_user
DB_PASSWORD=tu_password_seguro
DB_HOST=localhost
DB_PORT=3306
```

#### 3.2 Realizar Migraciones

```bash
# Crear migraciones
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate

# Crear superusuario para el admin de Django
python manage.py createsuperuser
# Sigue las instrucciones en pantalla
```

#### 3.3 Cargar Datos de Ejemplo (Opcional)

Puedes usar el script SQL o el comando de Django:

**Opción 1: Script SQL**
```bash
mysql -u dashboard_user -p dashboard_db < ../database/sample_data.sql
```

**Opción 2: Desde Django shell**
```bash
python manage.py shell
```

Luego en el shell de Python:
```python
from api.models import Category, Product, Sale
from decimal import Decimal

# Crear una categoría
cat = Category.objects.create(
    name='Electrónica',
    description='Productos electrónicos',
    is_active=True
)

# Crear un producto
prod = Product.objects.create(
    name='Laptop HP',
    category=cat,
    price=Decimal('12999.99'),
    stock=10,
    sku='ELEC-001',
    is_active=True
)

# Crear una venta
sale = Sale.objects.create(
    product=prod,
    quantity=2
)

print("Datos de ejemplo creados!")
exit()
```

#### 3.4 Verificar el Backend

```bash
# Iniciar servidor de desarrollo
python manage.py runserver

# Deberías ver:
# Starting development server at http://127.0.0.1:8000/
```

Abre tu navegador en:
- API: http://localhost:8000/api/
- Admin: http://localhost:8000/admin/ (usa el superusuario que creaste)

### Paso 4: Configurar el Frontend (React)

Abre una **nueva terminal** y navega al proyecto:

```bash
cd frontend

# Instalar dependencias
npm install

# Si tienes problemas, intenta:
npm install --legacy-peer-deps
```

#### 4.1 Configurar Variables de Entorno (Opcional)

Crea un archivo `.env` en la carpeta `frontend/`:

```bash
REACT_APP_API_URL=http://localhost:8000/api
```

#### 4.2 Iniciar el Frontend

```bash
npm start

# El navegador se abrirá automáticamente en:
# http://localhost:3000
```

## ✅ Verificación

Si todo está correcto, deberías ver:

1. **Backend** en http://localhost:8000/api/
   - Ver lista de endpoints de la API

2. **Admin de Django** en http://localhost:8000/admin/
   - Ingresar con tu superusuario
   - Ver modelos de Categorías, Productos y Ventas

3. **Frontend** en http://localhost:3000
   - Ver el dashboard con gráficos
   - Ver tarjetas de estadísticas
   - Ver tabla de ventas recientes

## 🎯 Primeros Pasos

### Agregar Datos desde el Admin

1. Ve a http://localhost:8000/admin/
2. Inicia sesión con tu superusuario
3. Agrega categorías, productos y ventas
4. Regresa al frontend para ver los cambios

### Usar la API

Puedes probar la API con herramientas como:
- **Postman**: https://www.postman.com/
- **cURL**: Desde la terminal
- **Navegador**: Para peticiones GET

Ejemplo con cURL:
```bash
# Listar productos
curl http://localhost:8000/api/products/

# Crear una categoría
curl -X POST http://localhost:8000/api/categories/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Nueva Categoría", "description": "Descripción"}'
```

## 🐛 Solución de Problemas Comunes

### Error: "No module named 'MySQLdb'"
```bash
# Windows
pip install mysqlclient

# Si falla en Windows, descarga el wheel desde:
# https://www.lfd.uci.edu/~gohlke/pythonlibs/#mysqlclient
# Luego: pip install archivo.whl

# macOS
brew install mysql-client pkg-config
pip install mysqlclient

# Linux
sudo apt-get install python3-dev default-libmysqlclient-dev build-essential
pip install mysqlclient
```

### Error: "Access denied for user"
- Verifica las credenciales en el archivo `.env`
- Asegúrate de que el usuario tenga permisos correctos en MySQL

### Error: "Port 3000 is already in use"
```bash
# Encuentra y mata el proceso usando el puerto 3000
# Windows (PowerShell):
Get-Process -Id (Get-NetTCPConnection -LocalPort 3000).OwningProcess | Stop-Process

# macOS/Linux:
lsof -ti:3000 | xargs kill -9
```

### Error: CORS
- Verifica que `django-cors-headers` esté instalado
- Revisa la configuración en `settings.py`
- Asegúrate de que `http://localhost:3000` esté en `CORS_ALLOWED_ORIGINS`

## 📚 Próximos Pasos

1. Lee la documentación de la API: `docs/API.md`
2. Explora el código fuente y personaliza según tus necesidades
3. Agrega más funcionalidades (autenticación, filtros avanzados, etc.)

## 🤝 Ayuda Adicional

Si encuentras problemas:
1. Revisa los logs de error en la terminal
2. Consulta la documentación oficial de [Django](https://docs.djangoproject.com/) y [React](https://react.dev/)
3. Abre un issue en GitHub

---

¡Felicitaciones! 🎉 Ya tienes tu dashboard funcionando.
