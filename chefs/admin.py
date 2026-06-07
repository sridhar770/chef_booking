from django.contrib import admin
from .models import Cuisine, Chef


@admin.register(Cuisine)
class CuisineAdmin(admin.ModelAdmin):
    list_display = ['name', 'emoji']


@admin.register(Chef)
class ChefAdmin(admin.ModelAdmin):
    list_display  = ['name', 'city', 'price', 'rating', 'experience', 'status', 'available']
    list_filter   = ['status', 'available', 'cuisine']
    search_fields = ['name', 'city']
    list_editable = ['status', 'available', 'rating']
    actions       = ['approve_chefs', 'reject_chefs']

    def approve_chefs(self, request, queryset):
        queryset.update(status='approved')
        self.message_user(request, f'{queryset.count()} chef(s) approved.')
    approve_chefs.short_description = '✅ Approve selected chefs'

    def reject_chefs(self, request, queryset):
        queryset.update(status='rejected')
        self.message_user(request, f'{queryset.count()} chef(s) rejected.')
    reject_chefs.short_description = '❌ Reject selected chefs'
