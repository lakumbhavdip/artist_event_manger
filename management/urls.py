from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'artists', views.ArtistViewSet)
router.register(r'events', views.EventViewSet)

urlpatterns = [
    # Web URLs
    path('', views.ArtistListView.as_view(), name='artist_list'),
    path('artists/create/', views.ArtistCreateView.as_view(), name='artist_create'),
    path('artists/<int:pk>/edit/', views.ArtistEditView.as_view(), name='artist_edit'),
    path('artists/<int:pk>/delete/', views.ArtistDeleteView.as_view(), name='artist_delete'),
    path('artists/<int:pk>/', views.ArtistDetailView.as_view(), name='artist_detail'),
    path('artists/<int:pk>/assign-event/', views.ArtistAssignEventView.as_view(), name='artist_assign_event'),
    
    path('events/', views.EventListView.as_view(), name='event_list'),
    path('events/create/', views.EventCreateEditView.as_view(), name='event_create'),
    path('events/<int:pk>/edit/', views.EventCreateEditView.as_view(), name='event_edit'),
    path('events/<int:pk>/delete/', views.EventDeleteView.as_view(), name='event_delete'),
    
    # API URLs
    path('api/', include(router.urls)),
]
