from django.contrib import admin
from django.utils.html import format_html
from .models import Contact, Product, NetworkNode


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['email', 'country', 'city', 'street', 'house_number']
    list_filter = ['country', 'city']
    search_fields = ['email', 'country', 'city']
    list_per_page = 20


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'model', 'release_date']
    list_filter = ['release_date']
    search_fields = ['name', 'model']
    list_per_page = 20


@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'node_type',
        'hierarchy_level',
        'supplier_link',
        'debt',
        'created_at'
    ]
    list_filter = ['node_type', 'contact__city', 'created_at']
    search_fields = ['name', 'contact__email', 'contact__city']
    filter_horizontal = ['products']
    readonly_fields = ['created_at', 'hierarchy_level']
    actions = ['clear_debt']
    list_per_page = 20

    def supplier_link(self, obj):
        if obj.supplier:
            return format_html(
                '<a href="{}">{}</a>',
                f'/admin/network/networknode/{obj.supplier.id}/change/',
                obj.supplier.name
            )
        return "Нет поставщика"
    supplier_link.short_description = 'Поставщик'

    def clear_debt(self, request, queryset):
        updated_count = queryset.update(debt=0)
        self.message_user(
            request,
            f'Задолженность очищена для {updated_count} объектов'
        )
    clear_debt.short_description = 'Очистить задолженность перед поставщиком'

    def get_queryset(self, request):
        return super().get_queryset(request).select_related(
            'contact', 'supplier'
        ).prefetch_related('products')

    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'node_type', 'supplier', 'debt')
        }),
        ('Контактная информация', {
            'fields': ('contact',)
        }),
        ('Продукты', {
            'fields': ('products',)
        }),
        ('Системная информация', {
            'fields': ('created_at', 'hierarchy_level'),
            'classes': ('collapse',)
        }),
    )