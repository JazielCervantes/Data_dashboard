"""
Modelos de datos para el Dashboard.

Este módulo define las entidades principales del sistema:
- Category: Categorías de productos
- Product: Productos disponibles
- Sale: Registro de ventas
"""

from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Category(models.Model):
    """
    Modelo para categorías de productos.
    
    Attributes:
        name (str): Nombre de la categoría
        description (str): Descripción detallada
        is_active (bool): Estado activo/inactivo
        created_at (datetime): Fecha de creación
        updated_at (datetime): Fecha de última actualización
    """
    
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name='Nombre',
        help_text='Nombre de la categoría'
    )
    description = models.TextField(
        blank=True,
        verbose_name='Descripción',
        help_text='Descripción detallada de la categoría'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Activo',
        help_text='Indica si la categoría está activa'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha de creación'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Última actualización'
    )

    class Meta:
        db_table = 'categories'
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
        ordering = ['name']
        indexes = [
            models.Index(fields=['name']),
            models.Index(fields=['is_active']),
        ]

    def __str__(self):
        return self.name

    def get_products_count(self):
        """Retorna el número de productos en esta categoría."""
        return self.products.count()


class Product(models.Model):
    """
    Modelo para productos.
    
    Attributes:
        name (str): Nombre del producto
        category (Category): Categoría a la que pertenece
        description (str): Descripción del producto
        price (Decimal): Precio unitario
        stock (int): Cantidad en inventario
        sku (str): Código único del producto
        is_active (bool): Estado activo/inactivo
        created_at (datetime): Fecha de creación
        updated_at (datetime): Fecha de última actualización
    """
    
    name = models.CharField(
        max_length=200,
        verbose_name='Nombre',
        help_text='Nombre del producto'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products',
        verbose_name='Categoría',
        help_text='Categoría del producto'
    )
    description = models.TextField(
        blank=True,
        verbose_name='Descripción',
        help_text='Descripción detallada del producto'
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name='Precio',
        help_text='Precio unitario del producto'
    )
    stock = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0)],
        verbose_name='Stock',
        help_text='Cantidad disponible en inventario'
    )
    sku = models.CharField(
        max_length=50,
        unique=True,
        verbose_name='SKU',
        help_text='Código único del producto'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Activo',
        help_text='Indica si el producto está activo'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha de creación'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Última actualización'
    )

    class Meta:
        db_table = 'products'
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['name']),
            models.Index(fields=['sku']),
            models.Index(fields=['category', 'is_active']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return f"{self.name} - ${self.price}"

    def is_in_stock(self):
        """Verifica si hay stock disponible."""
        return self.stock > 0

    def get_total_sales(self):
        """Retorna el total de ventas de este producto."""
        return self.sales.aggregate(
            total=models.Sum('total')
        )['total'] or Decimal('0.00')


class Sale(models.Model):
    """
    Modelo para registro de ventas.
    
    Attributes:
        product (Product): Producto vendido
        quantity (int): Cantidad vendida
        unit_price (Decimal): Precio unitario al momento de la venta
        total (Decimal): Total de la venta (cantidad * precio)
        sale_date (datetime): Fecha y hora de la venta
        customer_name (str): Nombre del cliente (opcional)
        notes (str): Notas adicionales
    """
    
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name='sales',
        verbose_name='Producto',
        help_text='Producto vendido'
    )
    quantity = models.IntegerField(
        validators=[MinValueValidator(1)],
        verbose_name='Cantidad',
        help_text='Cantidad vendida'
    )
    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name='Precio unitario',
        help_text='Precio unitario al momento de la venta'
    )
    total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Total',
        help_text='Total de la venta'
    )
    sale_date = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha de venta',
        help_text='Fecha y hora de la venta'
    )
    customer_name = models.CharField(
        max_length=200,
        blank=True,
        verbose_name='Cliente',
        help_text='Nombre del cliente'
    )
    notes = models.TextField(
        blank=True,
        verbose_name='Notas',
        help_text='Notas adicionales sobre la venta'
    )

    class Meta:
        db_table = 'sales'
        verbose_name = 'Venta'
        verbose_name_plural = 'Ventas'
        ordering = ['-sale_date']
        indexes = [
            models.Index(fields=['-sale_date']),
            models.Index(fields=['product', '-sale_date']),
        ]

    def __str__(self):
        return f"Venta #{self.id} - {self.product.name} x{self.quantity}"

    def save(self, *args, **kwargs):
        """
        Sobrescribe el método save para calcular el total automáticamente.
        """
        if not self.unit_price:
            self.unit_price = self.product.price
        
        self.total = self.quantity * self.unit_price
        super().save(*args, **kwargs)
