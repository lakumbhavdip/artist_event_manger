from rest_framework import serializers
from .models import Artist, Event
from django.utils import timezone
import datetime

class ArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = ['id', 'name', 'created_at']

    def validate_name(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError("Artist name cannot be empty.")
        if len(value) < 2:
            raise serializers.ValidationError("Artist name must be at least 2 characters long.")
        if value.isdigit():
            raise serializers.ValidationError("Artist name cannot be only numeric.")
        return value

class EventSerializer(serializers.ModelSerializer):
    # For ManyToMany relationship in API
    artist_ids = serializers.PrimaryKeyRelatedField(
        queryset=Artist.objects.all(), 
        many=True, 
        source='artists',
        required=False
    )

    class Meta:
        model = Event
        fields = ['id', 'name', 'event_date', 'artists', 'artist_ids', 'created_at']
        read_only_fields = ['artists']

    def validate_event_date(self, value):
        if value < timezone.now().date():
            raise serializers.ValidationError("Event date cannot be in the past.")
        return value

    def validate(self, data):
        # Unique together check (prevent duplicate event name on same date)
        name = data.get('name')
        event_date = data.get('event_date')
        
        # In case of update, exclude current instance
        instance = self.instance
        queryset = Event.objects.filter(name=name, event_date=event_date)
        if instance:
            queryset = queryset.exclude(pk=instance.pk)
            
        if queryset.exists():
            raise serializers.ValidationError("An event with this name already exists on this date.")
        
        return data
