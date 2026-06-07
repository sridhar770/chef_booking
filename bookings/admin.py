from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display  = ['user', 'chef', 'date', 'time', 'guests', 'status', 'total_amount']
    list_filter   = ['status', 'date']
    search_fields = ['user__username', 'chef__name']
    list_editable = ['status']
