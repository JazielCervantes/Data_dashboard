# 📡 Documentación de la API

Esta documentación describe todos los endpoints disponibles en la API REST del Dashboard.

## 🔗 URL Base

```
http://localhost:8000/api/
```

## 📋 Índice

- [Categorías](#categorías)
- [Productos](#productos)
- [Ventas](#ventas)
- [Dashboard](#dashboard)
- [Códigos de Respuesta](#códigos-de-respuesta)
- [Ejemplos de Uso](#ejemplos-de-uso)

---

## Categorías

### Listar Categorías

```http
GET /api/categories/
```

**Parámetros de Query (opcionales):**
- `is_active` (boolean): Filtrar por estado activo
- `search` (string): Buscar en nombre y descripción

**Respuesta:**
```json
{
  "count": 5,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Electrónica",
      "description": "Productos electrónicos",
      "is_active": true,
      "products_count": 10,
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

### Obtener Categoría

```http
GET /api/categories/{id}/
```

**Respuesta:**
```json
{
  "id": 1,
  "name": "Electrónica",
  "description": "Productos electrónicos",
  "is_active": true,
  "products_count": 10,
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

### Crear Categoría

```http
POST /api/categories/
```

**Body:**
```json
{
  "name": "Nueva Categoría",
  "description": "Descripción de la categoría",
  "is_active": true
}
```

**Respuesta:** 201 Created

### Actualizar Categoría

```http
PUT /api/categories/{id}/
```

**Body:**
```json
{
  "name": "Categoría Actualizada",
  "description": "Nueva descripción",
  "is_active": true
}
```

**Respuesta:** 200 OK

### Eliminar Categoría

```http
DELETE /api/categories/{id}/
```

**Respuesta:** 204 No Content

---

## Productos

### Listar Productos

```http
GET /api/products/
```

**Parámetros de Query (opcionales):**
- `category` (int): Filtrar por ID de categoría
- `is_active` (boolean): Filtrar por estado activo
- `search` (string): Buscar en nombre, SKU o descripción
- `min_price` (decimal): Precio mínimo
- `max_price` (decimal): Precio máximo

**Respuesta:**
```json
{
  "count": 15,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Laptop HP",
      "category": 1,
      "category_name": "Electrónica",
      "description": "Laptop profesional",
      "price": "12999.99",
      "stock": 10,
      "sku": "ELEC-001",
      "is_active": true,
      "in_stock": true,
      "total_sales": 25999.98,
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

### Obtener Producto

```http
GET /api/products/{id}/
```

### Crear Producto

```http
POST /api/products/
```

**Body:**
```json
{
  "name": "Nuevo Producto",
  "category": 1,
  "description": "Descripción del producto",
  "price": "999.99",
  "stock": 50,
  "sku": "PROD-001",
  "is_active": true
}
```

### Actualizar Producto

```http
PUT /api/products/{id}/
PATCH /api/products/{id}/
```

### Eliminar Producto

```http
DELETE /api/products/{id}/
```

### Productos con Stock Bajo

```http
GET /api/products/low_stock/
```

**Parámetros de Query:**
- `threshold` (int, default=10): Umbral de stock bajo

**Respuesta:**
```json
{
  "count": 3,
  "threshold": 10,
  "products": [
    {
      "id": 4,
      "name": "Audífonos Bluetooth",
      "stock": 8,
      "...": "..."
    }
  ]
}
```

---

## Ventas

### Listar Ventas

```http
GET /api/sales/
```

**Parámetros de Query (opcionales):**
- `product` (int): Filtrar por ID de producto
- `start_date` (date): Fecha inicial (YYYY-MM-DD)
- `end_date` (date): Fecha final (YYYY-MM-DD)
- `customer` (string): Buscar por nombre de cliente

**Respuesta:**
```json
{
  "count": 20,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "product": 1,
      "product_name": "Laptop HP",
      "product_sku": "ELEC-001",
      "quantity": 2,
      "unit_price": "12999.99",
      "total": "25999.98",
      "sale_date": "2024-01-15T14:30:00Z",
      "customer_name": "Juan Pérez",
      "notes": "Venta corporativa"
    }
  ]
}
```

### Obtener Venta

```http
GET /api/sales/{id}/
```

### Registrar Venta

```http
POST /api/sales/
```

**Body:**
```json
{
  "product": 1,
  "quantity": 3,
  "customer_name": "María García",
  "notes": "Pedido especial"
}
```

**Nota:** El `unit_price` y `total` se calculan automáticamente.

**Validaciones:**
- La cantidad debe ser mayor a 0
- Debe haber suficiente stock del producto
- El stock se reduce automáticamente al crear la venta

### Estadísticas de Ventas

```http
GET /api/sales/stats/
```

**Respuesta:**
```json
{
  "total_sales": "150000.00",
  "total_count": 45,
  "average_sale": "3333.33",
  "top_products": [
    {
      "product__name": "Laptop HP",
      "product__sku": "ELEC-001",
      "total_quantity": 15,
      "total_amount": "194999.85"
    }
  ]
}
```

---

## Dashboard

### Estadísticas Generales

```http
GET /api/dashboard/stats/
```

**Respuesta:**
```json
{
  "total_products": 15,
  "total_categories": 5,
  "total_sales": "150000.00",
  "total_sales_count": 45,
  "low_stock_products": 3,
  "recent_sales": [
    {
      "id": 1,
      "product_name": "Laptop HP",
      "quantity": 2,
      "total": "25999.98",
      "sale_date": "2024-01-15T14:30:00Z"
    }
  ]
}
```

### Datos para Gráfico de Ventas

```http
GET /api/dashboard/sales_chart/
```

**Parámetros de Query:**
- `days` (int, default=7): Número de días a mostrar

**Respuesta:**
```json
[
  {
    "date": "2024-01-15",
    "total": "25999.98",
    "sales_count": 3
  },
  {
    "date": "2024-01-16",
    "total": "15499.95",
    "sales_count": 5
  }
]
```

### Productos por Categoría

```http
GET /api/dashboard/products_by_category/
```

**Respuesta:**
```json
[
  {
    "category": "Electrónica",
    "count": 10,
    "total_value": "150000.00"
  },
  {
    "category": "Ropa",
    "count": 8,
    "total_value": "45000.00"
  }
]
```

---

## Códigos de Respuesta

| Código | Significado |
|--------|-------------|
| 200 | OK - Solicitud exitosa |
| 201 | Created - Recurso creado exitosamente |
| 204 | No Content - Eliminación exitosa |
| 400 | Bad Request - Error en los datos enviados |
| 404 | Not Found - Recurso no encontrado |
| 500 | Internal Server Error - Error del servidor |

---

## Ejemplos de Uso

### cURL

```bash
# Listar productos
curl http://localhost:8000/api/products/

# Crear categoría
curl -X POST http://localhost:8000/api/categories/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Tecnología",
    "description": "Productos tecnológicos",
    "is_active": true
  }'

# Registrar venta
curl -X POST http://localhost:8000/api/sales/ \
  -H "Content-Type: application/json" \
  -d '{
    "product": 1,
    "quantity": 2,
    "customer_name": "Carlos López"
  }'
```

### JavaScript (Fetch API)

```javascript
// Listar productos
fetch('http://localhost:8000/api/products/')
  .then(response => response.json())
  .then(data => console.log(data));

// Crear producto
fetch('http://localhost:8000/api/products/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    name: 'Nuevo Producto',
    category: 1,
    price: '999.99',
    stock: 50,
    sku: 'PROD-001'
  })
})
  .then(response => response.json())
  .then(data => console.log(data));
```

### Python (requests)

```python
import requests

# Listar productos
response = requests.get('http://localhost:8000/api/products/')
products = response.json()

# Crear venta
data = {
    'product': 1,
    'quantity': 3,
    'customer_name': 'Ana Martínez'
}
response = requests.post('http://localhost:8000/api/sales/', json=data)
sale = response.json()
```

---

## Paginación

Todos los endpoints de listado están paginados. La respuesta incluye:

```json
{
  "count": 100,           // Total de elementos
  "next": "url",          // Siguiente página
  "previous": "url",      // Página anterior
  "results": [...]        // Resultados de la página actual
}
```

Para cambiar el tamaño de página, modifica `PAGE_SIZE` en `settings.py`.

---

## Filtros y Búsqueda

La API soporta filtrado y búsqueda en varios endpoints:

```
GET /api/products/?category=1&search=laptop&min_price=1000
GET /api/sales/?start_date=2024-01-01&end_date=2024-01-31
```

---

## Autenticación

Actualmente la API permite acceso sin autenticación. Para producción, se recomienda:

1. Agregar Django REST Framework JWT
2. Configurar permisos por endpoint
3. Implementar throttling para prevenir abuso

Ver `docs/DEPLOYMENT.md` para más información.
