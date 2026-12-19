
from django.contrib import admin
from .models import Trip

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = (
        "destination",
        "user",
        "budget",
        "start_date",
        "days",
    )
    search_fields = ("destination", "user__username")
