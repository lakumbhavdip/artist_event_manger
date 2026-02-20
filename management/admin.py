from django.contrib import admin
from .models import Artist, Event

@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('name', 'event_date', 'created_at')
    list_filter = ('event_date',)
    search_fields = ('name',)
    filter_horizontal = ('artists',)
