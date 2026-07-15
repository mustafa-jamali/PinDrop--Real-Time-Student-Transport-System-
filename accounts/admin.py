from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Profile

class CustomUserAdmin(UserAdmin):
    model = User
    # Admin list view mein role dikhane ke liye
    list_display = ['username', 'email', 'role', 'is_staff', 'is_active']
    # User edit page par role ka option add karne ke liye
    fieldsets = UserAdmin.fieldsets + (
        ('Role Information', {'fields': ('role',)}),
    )
    # User creation page par role add karne ke liye
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Role Information', {'fields': ('role',)}),
    )

admin.site.register(User, CustomUserAdmin)
admin.site.register(Profile)