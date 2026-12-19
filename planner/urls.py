from django.urls import path
from . import views

urlpatterns = [
    path("create/", views.create_trip, name="create_trip"),
    path("my-trips/", views.my_trips, name="my_trips"),
    path("trip/<int:pk>/", views.trip_detail, name="trip_detail"),
    path("trip/<int:pk>/edit/", views.edit_trip, name="edit_trip"),
    path("trip/<int:pk>/delete/", views.delete_trip, name="delete_trip"),
]