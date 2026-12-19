
from django import forms
from .models import Trip
from datetime import date


class TripForm(forms.ModelForm):

    class Meta:
        model = Trip
        fields = [
            "destination",
            "budget",
            "start_date",
            "days",
        ]

        widgets = {
            "destination": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter destination"
            }),

            "budget": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Enter budget in INR",
                "min": "1"
            }),

            "start_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),

            "days": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "1",
                "max": "30"
            }),
        }

    def clean_start_date(self):
        start_date = self.cleaned_data["start_date"]

        if start_date < date.today():
            raise forms.ValidationError(
                "Travel date cannot be in the past."
            )

        return start_date
