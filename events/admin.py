from django.contrib import admin
from .models import Event, Location, Registration

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ['name', 'address', 'capacity']
    search_fields = ['name', 'address']

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'organizer', 'category', 'start_time', 'status', 'is_featured']
    list_filter = ['status', 'category', 'is_featured', 'created_at']
    search_fields = ['title', 'description']
    date_hierarchy = 'start_time'
    
@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ['user', 'event', 'status', 'created_at', 'attended']
    list_filter = ['status', 'attended', 'created_at']
    search_fields = ['user__username', 'event__title']