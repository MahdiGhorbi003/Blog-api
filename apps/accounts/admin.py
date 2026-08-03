from django.contrib.auth.admin import UserAdmin
from django.contrib import admin

from .forms import CustomUserChangeForm, CustomUserCreationForm
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm

    list_display = [
        'email',
        'is_staff',
        'is_superuser',
        'is_active',
        'date_joined',
    ]

    search_fields = [
        'email',
    ]

    list_filter = [
        'is_staff',
        'is_superuser',
        'is_active',
    ]

    ordering = [
        'email',
    ]

    readonly_fields = [
        'date_joined',
        'last_login',
    ]

    fieldsets = (
        (
            'Authentication',
            {
                'fields': (
                    'email',
                    'password',
                )
            },
        ),
        (
            'Personal information',
            {
                'fields': (
                    'first_name',
                    'last_name',
                    'birth_date',
                )
            },
        ),
        (
            'Permissions',
            {
                'fields': (
                    'is_active',
                    'is_staff',
                    'is_superuser',
                    'groups',
                    'user_permissions',
                )
            },
        ),
        (
            'Important dates',
            {
                'fields': (
                    'last_login',
                    'date_joined',
                )
            },
        ),
    )

    add_fieldsets = (
        (
            None,
            {
                'classes': ('wide',),
                'fields': (
                    'email',
                    'password1',
                    'password2',
                    'is_staff',
                    'is_superuser',
                    'is_active',
                ),
            },
        ),
    )
