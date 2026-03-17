from django.contrib import admin
from .models import Bus, Seat


@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ('name', 'number', 'source', 'destination', 'date', 'time', 'price', 'total_seats')
    search_fields = ('name', 'number', 'source', 'destination')
    list_filter = ('source', 'destination', 'date')


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ('bus', 'seat_number', 'is_booked')
    list_filter = ('bus', 'is_booked')
    search_fields = ('seat_number',)