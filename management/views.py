from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views import View
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib import messages
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Artist, Event
from .serializers import ArtistSerializer, EventSerializer
from itertools import groupby

# --- WEB VIEWS ---

class ArtistListView(View):
    def get(self, request):
        query = request.GET.get('q', '')
        per_page = request.GET.get('per_page', 10)
        try:
            per_page = int(per_page)
        except ValueError:
            per_page = 10
            
        artists_query = Artist.objects.all().order_by('-created_at')
        if query:
            artists_query = artists_query.filter(name=query)
        
        paginator = Paginator(artists_query, per_page)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        return render(request, 'management/artist_list.html', {
            'page_obj': page_obj,
            'query': query,
            'per_page': per_page,
            'all_artists': Artist.objects.all().order_by('name')
        })

class ArtistCreateView(View):
    def get(self, request):
        return render(request, 'management/artist_form.html')

    def post(self, request):
        data = request.POST.dict()
        serializer = ArtistSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            messages.success(request, "Artist created successfully.")
            return redirect('artist_list')
        return render(request, 'management/artist_form.html', {
            'errors': serializer.errors,
            'data': data
        })

class ArtistEditView(View):
    def get(self, request, pk):
        artist = get_object_or_404(Artist, pk=pk)
        return render(request, 'management/artist_form.html', {'artist': artist})

    def post(self, request, pk):
        artist = get_object_or_404(Artist, pk=pk)
        data = request.POST.dict()
        serializer = ArtistSerializer(artist, data=data)
        if serializer.is_valid():
            serializer.save()
            messages.success(request, "Artist updated successfully.")
            return redirect('artist_list')
        return render(request, 'management/artist_form.html', {
            'artist': artist,
            'errors': serializer.errors,
            'data': data
        })

class ArtistDeleteView(View):
    def post(self, request, pk):
        artist = get_object_or_404(Artist, pk=pk)
        artist.delete()
        messages.success(request, "Artist deleted successfully.")
        return redirect('artist_list')

class ArtistDetailView(View):
    def get(self, request, pk):
        artist = get_object_or_404(Artist, pk=pk)
        events = artist.events.all().order_by('event_date')
        
        # Group events by date
        grouped_events = []
        for date, items in groupby(events, lambda x: x.event_date):
            grouped_events.append({
                'date': date,
                'list': list(items)
            })
            
        return render(request, 'management/artist_detail.html', {
            'artist': artist,
            'grouped_events': grouped_events
        })

class ArtistAssignEventView(View):
    def get(self, request, pk):
        artist = get_object_or_404(Artist, pk=pk)
        # Get events where this artist is not already assigned
        events = Event.objects.exclude(artists=artist).order_by('event_date')
        return render(request, 'management/artist_assign_event.html', {
            'artist': artist,
            'events': events
        })

    def post(self, request, pk):
        artist = get_object_or_404(Artist, pk=pk)
        event_id = request.POST.get('event_id')
        if event_id:
            event = get_object_or_404(Event, pk=event_id)
            event.artists.add(artist)
            messages.success(request, f"Successfully assigned {artist.name} to {event.name}.")
        else:
            messages.error(request, "Please select an event.")
        return redirect('artist_detail', pk=pk)

class EventListView(View):
    def get(self, request):
        date_filter = request.GET.get('date', '')
        per_page = request.GET.get('per_page', 10)
        try:
            per_page = int(per_page)
        except ValueError:
            per_page = 10
            
        events = Event.objects.all().order_by('-created_at')
        if date_filter:
            events = events.filter(event_date=date_filter)
            
        paginator = Paginator(events, per_page)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        return render(request, 'management/event_list.html', {
            'page_obj': page_obj,
            'date_filter': date_filter,
            'per_page': per_page,
            'today': timezone.now().date()
        })

class EventCreateEditView(View):
    def get(self, request, pk=None):
        instance = get_object_or_404(Event, pk=pk) if pk else None
        artists = Artist.objects.all().order_by('name')
        return render(request, 'management/event_form.html', {
            'event': instance,
            'artists': artists,
            'selected_artists': instance.artists.values_list('id', flat=True) if instance else []
        })

    def post(self, request, pk=None):
        instance = get_object_or_404(Event, pk=pk) if pk else None
        data = request.POST.copy()
        artist_ids = request.POST.getlist('artists')
        
        # Prepare data for serializer
        serializer_data = {
            'name': data.get('name'),
            'event_date': data.get('event_date'),
            'artist_ids': artist_ids
        }
        
        serializer = EventSerializer(instance, data=serializer_data)
        if serializer.is_valid():
            serializer.save()
            messages.success(request, f"Event {'updated' if pk else 'created'} successfully.")
            return redirect('event_list')
        
        return render(request, 'management/event_form.html', {
            'event': instance,
            'artists': Artist.objects.all(),
            'selected_artists': [int(i) for i in artist_ids],
            'errors': serializer.errors,
            'data': serializer_data
        })

class EventDeleteView(View):
    def post(self, request, pk):
        event = get_object_or_404(Event, pk=pk)
        event.delete()
        messages.success(request, "Event deleted successfully.")
        return redirect('event_list')

# --- API VIEWS ---

class ArtistViewSet(viewsets.ModelViewSet):
    queryset = Artist.objects.all()
    serializer_class = ArtistSerializer

    @action(detail=True, methods=['get'])
    def events(self, request, pk=None):
        artist = self.get_object()
        events = artist.events.all()
        serializer = EventSerializer(events, many=True)
        return Response(serializer.data)

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
