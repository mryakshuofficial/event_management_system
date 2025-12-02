from django.db import models
from django.contrib.auth.models import User
from core.models import Event

class Review(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="reviews")  # changed
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_reviews")  # changed
    rating = models.IntegerField()
    comment = models.TextField(blank=True)

    class Meta:
        unique_together = ('event', 'user')

    def __str__(self):
        return f"{self.user.username} - {self.event.title}"
