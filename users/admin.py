from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_active', 'is_staff']
    list_filter = ['is_active', 'is_staff', 'is_superuser', 'date_joined']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    actions = ['activate_users', 'deactivate_users']

    def activate_users(self, request, queryset):
        updated_count = queryset.update(is_active=True)
        self.message_user(request, f'Активировано {updated_count} пользователей')

    activate_users.short_description = 'Активировать выбранных пользователей'

    def deactivate_users(self, request, queryset):
        updated_count = queryset.update(is_active=False)
        self.message_user(request, f'Деактивировано {updated_count} пользователей')

    deactivate_users.short_description = 'Деактивировать выбранных пользователей'