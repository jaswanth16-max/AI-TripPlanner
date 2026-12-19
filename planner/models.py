
from django.db import models
from django.contrib.auth.models import User


class Trip(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="trips"
    )

    destination = models.CharField(max_length=150)
    budget = models.PositiveIntegerField()
    start_date = models.DateField()
    days = models.PositiveIntegerField()

    itinerary = models.JSONField(default=dict, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.destination} - {self.user.username}"

    class Meta:
        ordering = ["-created_at"]
