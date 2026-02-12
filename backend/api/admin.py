"""
Configuración del panel de administración de Django.
"""

from django.contrib import admin
from .models import Category, Product, Sale


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """
    Configuración del admin para Category.
    """
    list_display = ['name', 'is_active', 'get_products_count', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('name', 'description', 'is_active')
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_products_count(self, obj):
        """Muestra el número de productos."""
        return obj.get_products_count()
    get_products_count.short_description = 'Productos'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """
    Configuración del admin para Product.
    """
    list_display = ['name', 'sku', 'category', 'price', 'stock', 'is_active', 'created_at']
    list_filter = ['category', 'is_active', 'created_at']
    search_fields = ['name', 'sku', 'description']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['price', 'stock', 'is_active']
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('name', 'sku', 'category', 'description')
        }),
        ('Precio e Inventario', {
            'fields': ('price', 'stock')
        }),
        ('Estado', {
            'fields': ('is_active',)
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['activate_products', 'deactivate_products']
    
    def activate_products(self, request, queryset):
        """Activar productos seleccionados."""
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} producto(s) activado(s).')
    activate_products.short_description = 'Activar productos seleccionados'
    
    def deactivate_products(self, request, queryset):
        """Desactivar productos seleccionados."""
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} producto(s) desactivado(s).')
    deactivate_products.short_description = 'Desactivar productos seleccionados'


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    """
    Configuración del admin para Sale.
    """
    list_display = ['id', 'product', 'quantity', 'unit_price', 'total', 'customer_name', 'sale_date']
    list_filter = ['sale_date', 'product__category']
    search_fields = ['product__name', 'customer_name', 'notes']
    readonly_fields = ['sale_date', 'total', 'unit_price']
    date_hierarchy = 'sale_date'
    
    fieldsets = (
        ('Información de la Venta', {
            'fields': ('product', 'quantity', 'unit_price', 'total')
        }),
        ('Cliente', {
            'fields': ('customer_name', 'notes')
        }),
        ('Fecha', {
            'fields': ('sale_date',)
        }),
    )
    
    def has_delete_permission(self, request, obj=None):
        """
        Restringir eliminación de ventas (solo lectura en producción).
        """
        return True  # Cambiar a False en producción
