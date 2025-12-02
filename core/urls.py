from django.urls import path
from .views import event_list_create
from . import views

# from .views import event_list_create, event_detail, event_update, event_delete
from .views import (
    event_list_create,
    event_detail,
    event_update,
    event_delete,
    event_reviews,
    rsvp_create,
    rsvp_update
)


from django.urls import path
from . import views

urlpatterns = [
    path('', views.events_list_page, name="events_list"),
    path('login/', views.front_login, name="login-page"),
    path("create-event/", views.front_create_event, name="create-event-page"),


    # API endpoints
    path('events/', views.event_list_create, name='api-event-list-create'),
    path('event/<int:event_id>/', views.event_detail_page, name='event_detail_page'),
    path('events/<int:event_id>/update/', views.event_update, name='api-event-update'),
    path('events/<int:event_id>/delete/', views.event_delete, name='api-event-delete'),
    path('events/<int:event_id>/reviews/', views.event_reviews, name='event_reviews'),
    path('events/<int:event_id>/rsvp/', views.rsvp_create, name='rsvp_create'),
    path('events/<int:event_id>/rsvp/<int:user_id>/', views.rsvp_update, name='rsvp_update'),
    path('events/<int:event_id>/rsvp_stats/', views.rsvp_stats, name="rsvp_stats"),

    # Optional for filtering + pagination
    path('api/events-list/', views.EventListView.as_view(), name='api-events-list-view'),
]
