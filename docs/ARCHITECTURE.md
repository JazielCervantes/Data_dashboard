# 🏗️ Arquitectura del Sistema

Este documento describe la arquitectura técnica del Data Dashboard.

## 📊 Visión General

El sistema sigue una arquitectura de **tres capas** con separación clara entre frontend, backend y base de datos:

```
┌─────────────────────────────────────────────────────┐
│                   FRONTEND (React)                   │
│                                                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐         │
│  │Dashboard │  │ Charts   │  │ Tables   │         │
│  └──────────┘  └──────────┘  └──────────┘         │
│                      ↓                              │
│              ┌──────────────┐                       │
│              │   Services   │                       │
│              │   (Axios)    │                       │
│              └──────────────┘                       │
└──────────────────────┬──────────────────────────────┘
                       │
                  HTTP/JSON
                       │
┌──────────────────────▼──────────────────────────────┐
│              BACKEND (Django REST)                   │
│                                                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐         │
│  │  Views   │  │Serializers│ │  Models  │         │
│  │(Control) │→ │  (JSON)   │→│  (ORM)   │         │
│  └──────────┘  └──────────┘  └──────────┘         │
│                                    ↓                │
└────────────────────────────────────┬────────────────┘
                                     │
                                 MySQL DB
                                     │
┌────────────────────────────────────▼────────────────┐
│                DATABASE (MySQL)                      │
│                                                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐         │
│  │Categories│  │ Products │  │  Sales   │         │
│  └──────────┘  └──────────┘  └──────────┘         │
└─────────────────────────────────────────────────────┘
```

## 🎯 Patrón de Diseño: MVC

### Backend (Django)

El backend implementa el patrón **Model-View-Controller (MVC)**:

#### **Model (Modelo)**
- Archivo: `api/models.py`
- Responsabilidad: Definir la estructura de datos y lógica de negocio
- Componentes:
  - `Category`: Categorías de productos
  - `Product`: Productos con inventario
  - `Sale`: Registro de ventas

```python
# Ejemplo de Modelo
class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, ...)
    price = models.DecimalField(...)
    stock = models.IntegerField(...)
    # ... métodos de negocio
```

#### **View (Controlador)**
- Archivo: `api/views.py`
- Responsabilidad: Manejar la lógica de las peticiones HTTP
- Componentes:
  - `CategoryViewSet`: CRUD de categorías
  - `ProductViewSet`: CRUD de productos
  - `SaleViewSet`: CRUD de ventas
  - `DashboardViewSet`: Estadísticas y agregaciones

```python
# Ejemplo de Vista (Controlador)
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    def get_queryset(self):
        # Lógica de filtrado
        return queryset.filter(...)
```

#### **Serializer (Presentación)**
- Archivo: `api/serializers.py`
- Responsabilidad: Convertir modelos a JSON y validar datos
- Componentes:
  - `CategorySerializer`
  - `ProductSerializer`
  - `SaleSerializer`

```python
# Ejemplo de Serializador
class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name')
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'category_name', ...]
```

### Frontend (React)

El frontend sigue una arquitectura de **componentes**:

#### **Componentes de Presentación**
- `Dashboard.jsx`: Componente principal
- `StatsCards.jsx`: Tarjetas de estadísticas
- `SalesChart.jsx`: Gráfico de ventas
- `ProductsByCategoryChart.jsx`: Gráfico de categorías
- `RecentSales.jsx`: Tabla de ventas

#### **Servicios**
- `services/api.js`: Comunicación HTTP con el backend
- Funciones organizadas por entidad:
  - `categoryService`
  - `productService`
  - `saleService`
  - `dashboardService`

```javascript
// Ejemplo de Servicio
export const productService = {
  getAll: async (params = {}) => {
    const response = await api.get(API_ENDPOINTS.products, { params });
    return response.data;
  },
  // ... más métodos
};
```

## 🔄 Flujo de Datos

### Lectura de Datos (GET)

```
1. Usuario interactúa con UI
          ↓
2. Componente React llama al servicio
          ↓
3. Servicio hace petición HTTP GET
          ↓
4. Django recibe la petición en la Vista
          ↓
5. Vista consulta el Modelo (ORM → MySQL)
          ↓
6. Modelo devuelve QuerySet
          ↓
7. Serializador convierte a JSON
          ↓
8. Vista devuelve Response
          ↓
9. Servicio recibe JSON
          ↓
10. Componente actualiza estado
          ↓
11. React re-renderiza UI
```

### Escritura de Datos (POST/PUT)

```
1. Usuario envía formulario
          ↓
2. Componente llama al servicio con datos
          ↓
3. Servicio hace petición HTTP POST/PUT
          ↓
4. Django recibe en la Vista
          ↓
5. Serializador valida los datos
          ↓
6. Vista crea/actualiza en el Modelo
          ↓
7. Modelo guarda en MySQL
          ↓
8. Serializador devuelve JSON
          ↓
9. Vista devuelve Response (201/200)
          ↓
10. Componente actualiza UI
```

## 🗄️ Modelo de Datos

### Diagrama Entidad-Relación

```
┌──────────────┐
│  Category    │
│──────────────│
│ id (PK)      │
│ name         │
│ description  │
│ is_active    │
│ created_at   │
│ updated_at   │
└──────┬───────┘
       │
       │ 1:N
       │
┌──────▼───────┐
│  Product     │
│──────────────│
│ id (PK)      │
│ name         │
│ category_id  │ FK → Category
│ description  │
│ price        │
│ stock        │
│ sku (UNIQUE) │
│ is_active    │
│ created_at   │
│ updated_at   │
└──────┬───────┘
       │
       │ 1:N
       │
┌──────▼───────┐
│    Sale      │
│──────────────│
│ id (PK)      │
│ product_id   │ FK → Product
│ quantity     │
│ unit_price   │
│ total        │
│ sale_date    │
│ customer_name│
│ notes        │
└──────────────┘
```

### Relaciones

- **Category → Product**: 1:N (Una categoría tiene muchos productos)
- **Product → Sale**: 1:N (Un producto puede tener muchas ventas)

### Índices

Para optimizar el rendimiento:

```python
# En models.py
class Meta:
    indexes = [
        models.Index(fields=['name']),
        models.Index(fields=['sku']),
        models.Index(fields=['-created_at']),
    ]
```

## 🔐 Seguridad

### Backend

- **CORS configurado** para aceptar solo localhost:3000
- **Validaciones** en serializadores
- **QuerySets optimizados** con select_related/prefetch_related
- **Protección CSRF** habilitada (Django default)

### Frontend

- **Validación de datos** antes de enviar
- **Manejo de errores** en peticiones
- **Sanitización** de inputs de usuario

### Base de Datos

- **Claves foráneas** con ON DELETE PROTECT
- **Validadores** a nivel de modelo
- **Charset utf8mb4** para soporte Unicode completo

## 📈 Escalabilidad

### Optimizaciones Implementadas

1. **Paginación**: Limita resultados a 10 por página
2. **Select Related**: Reduce queries N+1
3. **Índices**: En campos frecuentemente consultados
4. **Caché**: Potencial para implementar con Redis

### Recomendaciones para Producción

```python
# settings.py
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}

# En views
from django.views.decorators.cache import cache_page

@cache_page(60 * 5)  # Cache 5 minutos
def stats(self, request):
    ...
```

## 🧪 Testing

### Estructura de Tests

```
backend/
└── api/
    └── tests/
        ├── __init__.py
        ├── test_models.py
        ├── test_views.py
        ├── test_serializers.py
        └── test_integration.py
```

### Ejemplo de Test

```python
# test_models.py
from django.test import TestCase
from api.models import Product, Category

class ProductModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name='Test Category'
        )
    
    def test_product_creation(self):
        product = Product.objects.create(
            name='Test Product',
            category=self.category,
            price=100.00,
            stock=10,
            sku='TEST-001'
        )
        self.assertEqual(product.name, 'Test Product')
        self.assertTrue(product.is_in_stock())
```

## 🚀 Deployment

### Arquitectura de Producción

```
                    Internet
                       │
                       ▼
                  ┌────────┐
                  │ Nginx  │ (Reverse Proxy)
                  └───┬────┘
                      │
          ┌───────────┴───────────┐
          │                       │
     ┌────▼────┐            ┌─────▼─────┐
     │ React   │            │  Django   │
     │ (Build) │            │ (Gunicorn)│
     └─────────┘            └─────┬─────┘
                                  │
                            ┌─────▼─────┐
                            │   MySQL   │
                            └───────────┘
```

### Stack Recomendado

- **Frontend**: Vercel, Netlify, o AWS S3 + CloudFront
- **Backend**: Heroku, Railway, DigitalOcean, o AWS EC2
- **Database**: AWS RDS, PlanetScale, o MySQL dedicado
- **Servidor Web**: Nginx + Gunicorn
- **SSL**: Let's Encrypt (certbot)

## 📚 Dependencias

### Backend
- Django 4.2+
- Django REST Framework 3.14+
- mysqlclient 2.2+
- django-cors-headers 4.3+
- python-decouple 3.8+

### Frontend
- React 18.2+
- Axios 1.6+
- Chart.js 4.4+
- react-chartjs-2 5.2+

## 🔧 Configuración

### Variables de Entorno

**Backend (.env)**
```env
SECRET_KEY=...
DEBUG=True/False
DB_NAME=...
DB_USER=...
DB_PASSWORD=...
```

**Frontend (.env)**
```env
REACT_APP_API_URL=http://localhost:8000/api
```

## 📖 Recursos Adicionales

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [React Documentation](https://react.dev/)
- [MySQL Documentation](https://dev.mysql.com/doc/)

---

Este documento evoluciona con el proyecto. Última actualización: 2026
