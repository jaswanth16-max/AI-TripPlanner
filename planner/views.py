
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.conf import settings

from .models import Trip
from .forms import TripForm
from .ai import generate_itinerary


def home(request):
    return render(request, "planner/home.html")


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()

    return render(
        request,
        "planner/register.html",
        {"form": form}
    )


@login_required
def create_trip(request):
    if request.method == "POST":
        form = TripForm(request.POST)

        if form.is_valid():
            trip = form.save(commit=False)
            trip.user = request.user

            try:
                itinerary = generate_itinerary(
                    trip.destination,
                    trip.budget,
                    trip.start_date,
                    trip.days
                )

                trip.itinerary = itinerary
                trip.save()

                messages.success(
                    request,
                    "Your AI travel plan was generated!"
                )

                return redirect("trip_detail", pk=trip.pk)

            except Exception as e:
                messages.error(
                    request,
                    f"Unable to generate trip: {str(e)}"
                )
    else:
        form = TripForm()

    return render(
        request,
        "planner/create_trip.html",
        {"form": form}
    )


@login_required
def my_trips(request):
    trips = Trip.objects.filter(user=request.user)

    return render(
        request,
        "planner/my_trips.html",
        {"trips": trips}
    )


@login_required
def trip_detail(request, pk):
    trip = get_object_or_404(
        Trip,
        pk=pk,
        user=request.user
    )

    context = {
        "trip": trip,
        "google_maps_api_key": settings.GOOGLE_MAPS_API_KEY,
    }

    return render(
        request,
        "planner/trip_detail.html",
        context
    )


@login_required
def edit_trip(request, pk):
    trip = get_object_or_404(
        Trip,
        pk=pk,
        user=request.user
    )

    if request.method == "POST":
        form = TripForm(request.POST, instance=trip)

        if form.is_valid():
            updated_trip = form.save(commit=False)

            try:
                updated_trip.itinerary = generate_itinerary(
                    updated_trip.destination,
                    updated_trip.budget,
                    updated_trip.start_date,
                    updated_trip.days
                )

                updated_trip.save()

                messages.success(
                    request,
                    "Trip updated successfully!"
                )

                return redirect("trip_detail", pk=trip.pk)

            except Exception as e:
                messages.error(
                    request,
                    f"AI generation failed: {str(e)}"
                )
    else:
        form = TripForm(instance=trip)

    return render(
        request,
        "planner/create_trip.html",
        {
            "form": form,
            "editing": True
        }
    )


@login_required
def delete_trip(request, pk):
    trip = get_object_or_404(
        Trip,
        pk=pk,
        user=request.user
    )

    if request.method == "POST":
        trip.delete()

        messages.success(
            request,
            "Trip deleted successfully!"
        )

        return redirect("my_trips")

    return render(
        request,
        "planner/confirm_delete.html",
        {"trip": trip}
    )
