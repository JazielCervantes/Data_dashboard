"""
Tests para la API del Dashboard.

Para ejecutar los tests:
    python manage.py test
"""

from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from decimal import Decimal
from api.models import Category, Product, Sale


class CategoryAPITestCase(TestCase):
    """Tests para el endpoint de categorías."""
    
    def setUp(self):
        self.client = APIClient()
        self.category = Category.objects.create(
            name='Test Category',
            description='Test Description',
            is_active=True
        )
    
    def test_list_categories(self):
        """Test listar categorías."""
        response = self.client.get('/api/categories/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
    
    def test_create_category(self):
        """Test crear categoría."""
        data = {
            'name': 'New Category',
            'description': 'New Description',
            'is_active': True
        }
        response = self.client.post('/api/categories/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Category.objects.count(), 2)
    
    def test_get_category(self):
        """Test obtener categoría específica."""
        response = self.client.get(f'/api/categories/{self.category.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Test Category')
    
    def test_update_category(self):
        """Test actualizar categoría."""
        data = {
            'name': 'Updated Category',
            'description': 'Updated Description',
            'is_active': False
        }
        response = self.client.put(
            f'/api/categories/{self.category.id}/',
            data
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.category.refresh_from_db()
        self.assertEqual(self.category.name, 'Updated Category')
    
    def test_delete_category(self):
        """Test eliminar categoría."""
        response = self.client.delete(f'/api/categories/{self.category.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Category.objects.count(), 0)


class ProductAPITestCase(TestCase):
    """Tests para el endpoint de productos."""
    
    def setUp(self):
        self.client = APIClient()
        self.category = Category.objects.create(
            name='Electronics',
            is_active=True
        )
        self.product = Product.objects.create(
            name='Laptop',
            category=self.category,
            price=Decimal('999.99'),
            stock=10,
            sku='ELEC-001',
            is_active=True
        )
    
    def test_list_products(self):
        """Test listar productos."""
        response = self.client.get('/api/products/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
    
    def test_create_product(self):
        """Test crear producto."""
        data = {
            'name': 'Mouse',
            'category': self.category.id,
            'price': '29.99',
            'stock': 50,
            'sku': 'ELEC-002',
            'is_active': True
        }
        response = self.client.post('/api/products/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 2)
    
    def test_filter_products_by_category(self):
        """Test filtrar productos por categoría."""
        response = self.client.get(
            f'/api/products/?category={self.category.id}'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
    
    def test_low_stock_products(self):
        """Test obtener productos con stock bajo."""
        # Crear producto con stock bajo
        Product.objects.create(
            name='Low Stock Item',
            category=self.category,
            price=Decimal('19.99'),
            stock=5,
            sku='LOW-001',
            is_active=True
        )
        
        response = self.client.get('/api/products/low_stock/?threshold=10')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)


class SaleAPITestCase(TestCase):
    """Tests para el endpoint de ventas."""
    
    def setUp(self):
        self.client = APIClient()
        self.category = Category.objects.create(
            name='Electronics',
            is_active=True
        )
        self.product = Product.objects.create(
            name='Laptop',
            category=self.category,
            price=Decimal('999.99'),
            stock=10,
            sku='ELEC-001',
            is_active=True
        )
    
    def test_create_sale(self):
        """Test crear venta."""
        initial_stock = self.product.stock
        
        data = {
            'product': self.product.id,
            'quantity': 2,
            'customer_name': 'John Doe'
        }
        response = self.client.post('/api/sales/', data)
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Sale.objects.count(), 1)
        
        # Verificar que el stock se redujo
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, initial_stock - 2)
        
        # Verificar cálculo automático del total
        sale = Sale.objects.first()
        expected_total = Decimal('999.99') * 2
        self.assertEqual(sale.total, expected_total)
    
    def test_sale_insufficient_stock(self):
        """Test venta con stock insuficiente."""
        data = {
            'product': self.product.id,
            'quantity': 100  # Más del stock disponible
        }
        response = self.client.post('/api/sales/', data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_sales_stats(self):
        """Test estadísticas de ventas."""
        # Crear algunas ventas
        Sale.objects.create(
            product=self.product,
            quantity=2
        )
        Sale.objects.create(
            product=self.product,
            quantity=1
        )
        
        response = self.client.get('/api/sales/stats/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['total_count'], 2)


class DashboardAPITestCase(TestCase):
    """Tests para el endpoint del dashboard."""
    
    def setUp(self):
        self.client = APIClient()
        self.category = Category.objects.create(
            name='Electronics',
            is_active=True
        )
        self.product = Product.objects.create(
            name='Laptop',
            category=self.category,
            price=Decimal('999.99'),
            stock=10,
            sku='ELEC-001',
            is_active=True
        )
        self.sale = Sale.objects.create(
            product=self.product,
            quantity=2
        )
    
    def test_dashboard_stats(self):
        """Test estadísticas del dashboard."""
        response = self.client.get('/api/dashboard/stats/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Verificar estructura de respuesta
        self.assertIn('total_products', response.data)
        self.assertIn('total_categories', response.data)
        self.assertIn('total_sales', response.data)
        self.assertIn('recent_sales', response.data)
        
        # Verificar valores
        self.assertEqual(response.data['total_products'], 1)
        self.assertEqual(response.data['total_categories'], 1)
    
    def test_sales_chart(self):
        """Test datos para gráfico de ventas."""
        response = self.client.get('/api/dashboard/sales_chart/?days=7')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIsInstance(response.data, list)
    
    def test_products_by_category(self):
        """Test productos por categoría."""
        response = self.client.get('/api/dashboard/products_by_category/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIsInstance(response.data, list)
        self.assertGreater(len(response.data), 0)


class ModelTestCase(TestCase):
    """Tests para los modelos."""
    
    def setUp(self):
        self.category = Category.objects.create(
            name='Test Category',
            is_active=True
        )
        self.product = Product.objects.create(
            name='Test Product',
            category=self.category,
            price=Decimal('100.00'),
            stock=20,
            sku='TEST-001',
            is_active=True
        )
    
    def test_category_str(self):
        """Test método __str__ de Category."""
        self.assertEqual(str(self.category), 'Test Category')
    
    def test_product_str(self):
        """Test método __str__ de Product."""
        expected = f"{self.product.name} - ${self.product.price}"
        self.assertEqual(str(self.product), expected)
    
    def test_product_is_in_stock(self):
        """Test método is_in_stock de Product."""
        self.assertTrue(self.product.is_in_stock())
        
        # Sin stock
        self.product.stock = 0
        self.assertFalse(self.product.is_in_stock())
    
    def test_sale_auto_calculate_total(self):
        """Test cálculo automático del total en Sale."""
        sale = Sale.objects.create(
            product=self.product,
            quantity=5
        )
        
        # El unit_price debe ser igual al precio del producto
        self.assertEqual(sale.unit_price, self.product.price)
        
        # El total debe calcularse automáticamente
        expected_total = Decimal('100.00') * 5
        self.assertEqual(sale.total, expected_total)


# Ejecutar tests:
# python manage.py test
# python manage.py test api.tests.CategoryAPITestCase
# python manage.py test api.tests.ProductAPITestCase.test_create_product
