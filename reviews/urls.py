from django.urls import path
from .views import review_list_create

urlpatterns = [
    path("events/<int:event_id>/reviews/", review_list_create, name="review_list_create"),
]
