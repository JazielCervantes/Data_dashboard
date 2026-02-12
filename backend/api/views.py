"""
Vistas (Controladores) para la API REST.

Este módulo define las vistas que manejan las peticiones HTTP.
Sigue el patrón MVC donde las vistas actúan como controladores.
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum, Count, F, Q
from django.utils import timezone
from datetime import timedelta
from decimal import Decimal

from .models import Category, Product, Sale
from .serializers import (
    CategorySerializer,
    ProductSerializer,
    SaleSerializer,
    DashboardStatsSerializer,
    SalesChartSerializer,
    ProductsByCategorySerializer
)


class CategoryViewSet(viewsets.ModelViewSet):
    """
    ViewSet para manejar operaciones CRUD de categorías.
    
    Endpoints:
        GET /api/categories/ - Listar categorías
        POST /api/categories/ - Crear categoría
        GET /api/categories/{id}/ - Obtener categoría
        PUT /api/categories/{id}/ - Actualizar categoría
        DELETE /api/categories/{id}/ - Eliminar categoría
    """
    
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    
    def get_queryset(self):
        """
        Filtrar categorías según parámetros de query.
        """
        queryset = Category.objects.all()
        
        # Filtrar por estado activo
        is_active = self.request.query_params.get('is_active')
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        
        # Buscar por nombre
        search = self.request.query_params.get('search')
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) | 
                Q(description__icontains=search)
            )
        
        return queryset


class ProductViewSet(viewsets.ModelViewSet):
    """
    ViewSet para manejar operaciones CRUD de productos.
    
    Endpoints:
        GET /api/products/ - Listar productos
        POST /api/products/ - Crear producto
        GET /api/products/{id}/ - Obtener producto
        PUT /api/products/{id}/ - Actualizar producto
        DELETE /api/products/{id}/ - Eliminar producto
        GET /api/products/low_stock/ - Productos con stock bajo
    """
    
    queryset = Product.objects.select_related('category').all()
    serializer_class = ProductSerializer
    
    def get_queryset(self):
        """
        Filtrar productos según parámetros de query.
        """
        queryset = Product.objects.select_related('category').all()
        
        # Filtrar por categoría
        category_id = self.request.query_params.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)
        
        # Filtrar por estado activo
        is_active = self.request.query_params.get('is_active')
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        
        # Buscar por nombre o SKU
        search = self.request.query_params.get('search')
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) | 
                Q(sku__icontains=search) |
                Q(description__icontains=search)
            )
        
        # Filtrar por rango de precio
        min_price = self.request.query_params.get('min_price')
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        
        max_price = self.request.query_params.get('max_price')
        if max_price:
            queryset = queryset.filter(price__lte=max_price)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        """
        Retorna productos con stock bajo (< 10 unidades).
        
        GET /api/products/low_stock/
        """
        threshold = int(request.query_params.get('threshold', 10))
        products = self.get_queryset().filter(stock__lt=threshold, is_active=True)
        serializer = self.get_serializer(products, many=True)
        
        return Response({
            'count': products.count(),
            'threshold': threshold,
            'products': serializer.data
        })


class SaleViewSet(viewsets.ModelViewSet):
    """
    ViewSet para manejar operaciones CRUD de ventas.
    
    Endpoints:
        GET /api/sales/ - Listar ventas
        POST /api/sales/ - Registrar venta
        GET /api/sales/{id}/ - Obtener venta
        PUT /api/sales/{id}/ - Actualizar venta
        DELETE /api/sales/{id}/ - Eliminar venta
        GET /api/sales/stats/ - Estadísticas de ventas
    """
    
    queryset = Sale.objects.select_related('product', 'product__category').all()
    serializer_class = SaleSerializer
    
    def get_queryset(self):
        """
        Filtrar ventas según parámetros de query.
        """
        queryset = Sale.objects.select_related('product', 'product__category').all()
        
        # Filtrar por producto
        product_id = self.request.query_params.get('product')
        if product_id:
            queryset = queryset.filter(product_id=product_id)
        
        # Filtrar por rango de fechas
        start_date = self.request.query_params.get('start_date')
        if start_date:
            queryset = queryset.filter(sale_date__gte=start_date)
        
        end_date = self.request.query_params.get('end_date')
        if end_date:
            queryset = queryset.filter(sale_date__lte=end_date)
        
        # Buscar por cliente
        customer = self.request.query_params.get('customer')
        if customer:
            queryset = queryset.filter(customer_name__icontains=customer)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """
        Retorna estadísticas generales de ventas.
        
        GET /api/sales/stats/
        """
        # Estadísticas generales
        stats = Sale.objects.aggregate(
            total_sales=Sum('total'),
            total_count=Count('id'),
            avg_sale=Sum('total') / Count('id') if Sale.objects.count() > 0 else 0
        )
        
        # Top 5 productos más vendidos
        top_products = Sale.objects.values(
            'product__name',
            'product__sku'
        ).annotate(
            total_quantity=Sum('quantity'),
            total_amount=Sum('total')
        ).order_by('-total_quantity')[:5]
        
        return Response({
            'total_sales': stats['total_sales'] or Decimal('0.00'),
            'total_count': stats['total_count'],
            'average_sale': round(stats['avg_sale'] or Decimal('0.00'), 2),
            'top_products': list(top_products)
        })


class DashboardViewSet(viewsets.ViewSet):
    """
    ViewSet para el dashboard principal.
    
    Endpoints:
        GET /api/dashboard/stats/ - Estadísticas generales
        GET /api/dashboard/sales_chart/ - Datos para gráfico de ventas
        GET /api/dashboard/products_by_category/ - Productos por categoría
    """
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """
        Retorna estadísticas generales del dashboard.
        
        GET /api/dashboard/stats/
        """
        # Contar totales
        total_products = Product.objects.filter(is_active=True).count()
        total_categories = Category.objects.filter(is_active=True).count()
        
        # Ventas totales
        sales_data = Sale.objects.aggregate(
            total=Sum('total'),
            count=Count('id')
        )
        
        # Productos con stock bajo
        low_stock = Product.objects.filter(
            stock__lt=10,
            is_active=True
        ).count()
        
        # Ventas recientes (últimas 5)
        recent_sales = Sale.objects.select_related(
            'product'
        ).order_by('-sale_date')[:5]
        
        data = {
            'total_products': total_products,
            'total_categories': total_categories,
            'total_sales': sales_data['total'] or Decimal('0.00'),
            'total_sales_count': sales_data['count'],
            'low_stock_products': low_stock,
            'recent_sales': SaleSerializer(recent_sales, many=True).data
        }
        
        return Response(data)
    
    @action(detail=False, methods=['get'])
    def sales_chart(self, request):
        """
        Retorna datos para gráfico de ventas por día.
        
        GET /api/dashboard/sales_chart/?days=7
        """
        days = int(request.query_params.get('days', 7))
        end_date = timezone.now()
        start_date = end_date - timedelta(days=days)
        
        # Agrupar ventas por día
        sales_by_day = Sale.objects.filter(
            sale_date__gte=start_date
        ).extra(
            select={'date': 'DATE(sale_date)'}
        ).values('date').annotate(
            total=Sum('total'),
            sales_count=Count('id')
        ).order_by('date')
        
        return Response(list(sales_by_day))
    
    @action(detail=False, methods=['get'])
    def products_by_category(self, request):
        """
        Retorna productos agrupados por categoría.
        
        GET /api/dashboard/products_by_category/
        """
        data = Category.objects.filter(
            is_active=True
        ).annotate(
            count=Count('products', filter=Q(products__is_active=True)),
            total_value=Sum(
                F('products__price') * F('products__stock'),
                filter=Q(products__is_active=True)
            )
        ).values('name', 'count', 'total_value').order_by('-count')
        
        result = [
            {
                'category': item['name'],
                'count': item['count'],
                'total_value': item['total_value'] or Decimal('0.00')
            }
            for item in data
        ]
        
        return Response(result)
