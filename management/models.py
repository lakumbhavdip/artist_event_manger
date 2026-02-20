from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

class Artist(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    def clean(self):
        if not self.name or len(self.name.strip()) < 2:
            raise ValidationError({'name': "Artist name must be at least 2 characters long."})
        if self.name.isdigit():
            raise ValidationError({'name': "Artist name cannot be only numeric."})

class Event(models.Model):
    name = models.CharField(max_length=255)
    event_date = models.DateField()
    artists = models.ManyToManyField(Artist, related_name='events')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Prevent duplicate event name on same date
        unique_together = ('name', 'event_date')
        ordering = ['event_date']

    def __str__(self):
        return self.name

    def clean(self):
        if self.event_date and self.event_date < timezone.now().date():
            raise ValidationError({'event_date': "Event date cannot be in the past."})
