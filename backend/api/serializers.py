"""
Serializadores para la API REST.

Este módulo define cómo los modelos se convierten a JSON y viceversa.
"""

from rest_framework import serializers
from .models import Category, Product, Sale
from decimal import Decimal


class CategorySerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo Category.
    """
    products_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = [
            'id',
            'name',
            'description',
            'is_active',
            'products_count',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'products_count']

    def get_products_count(self, obj):
        """Retorna el número de productos en esta categoría."""
        return obj.get_products_count()


class ProductSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo Product.
    """
    category_name = serializers.CharField(source='category.name', read_only=True)
    in_stock = serializers.SerializerMethodField()
    total_sales = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'category',
            'category_name',
            'description',
            'price',
            'stock',
            'sku',
            'is_active',
            'in_stock',
            'total_sales',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'in_stock', 'total_sales']

    def get_in_stock(self, obj):
        """Indica si el producto tiene stock disponible."""
        return obj.is_in_stock()

    def get_total_sales(self, obj):
        """Retorna el total de ventas del producto."""
        return float(obj.get_total_sales())

    def validate_price(self, value):
        """Valida que el precio sea mayor a 0."""
        if value <= 0:
            raise serializers.ValidationError("El precio debe ser mayor a 0")
        return value

    def validate_stock(self, value):
        """Valida que el stock no sea negativo."""
        if value < 0:
            raise serializers.ValidationError("El stock no puede ser negativo")
        return value


class SaleSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo Sale.
    """
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_sku = serializers.CharField(source='product.sku', read_only=True)

    class Meta:
        model = Sale
        fields = [
            'id',
            'product',
            'product_name',
            'product_sku',
            'quantity',
            'unit_price',
            'total',
            'sale_date',
            'customer_name',
            'notes'
        ]
        read_only_fields = ['id', 'total', 'sale_date', 'unit_price']

    def validate_quantity(self, value):
        """Valida que la cantidad sea mayor a 0."""
        if value <= 0:
            raise serializers.ValidationError("La cantidad debe ser mayor a 0")
        return value

    def validate(self, data):
        """
        Valida que haya suficiente stock del producto.
        """
        product = data.get('product')
        quantity = data.get('quantity')

        if product and quantity:
            if product.stock < quantity:
                raise serializers.ValidationError({
                    'quantity': f'Stock insuficiente. Disponible: {product.stock}'
                })

        return data

    def create(self, validated_data):
        """
        Crea una venta y actualiza el stock del producto.
        """
        product = validated_data['product']
        quantity = validated_data['quantity']

        # Actualizar stock
        product.stock -= quantity
        product.save()

        # Crear venta
        sale = Sale.objects.create(**validated_data)
        return sale


class DashboardStatsSerializer(serializers.Serializer):
    """
    Serializador para estadísticas del dashboard.
    """
    total_products = serializers.IntegerField()
    total_categories = serializers.IntegerField()
    total_sales = serializers.DecimalField(max_digits=10, decimal_places=2)
    total_sales_count = serializers.IntegerField()
    low_stock_products = serializers.IntegerField()
    recent_sales = SaleSerializer(many=True)


class SalesChartSerializer(serializers.Serializer):
    """
    Serializador para datos de gráficos de ventas.
    """
    date = serializers.DateField()
    total = serializers.DecimalField(max_digits=10, decimal_places=2)
    sales_count = serializers.IntegerField()


class ProductsByCategorySerializer(serializers.Serializer):
    """
    Serializador para productos agrupados por categoría.
    """
    category = serializers.CharField()
    count = serializers.IntegerField()
    total_value = serializers.DecimalField(max_digits=10, decimal_places=2)
