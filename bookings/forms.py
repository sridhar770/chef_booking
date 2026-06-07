from django import forms
from .models import Booking
from datetime import date


class BookingForm(forms.ModelForm):
    class Meta:
        model  = Booking
        fields = ['date', 'time', 'guests', 'special_request']
        widgets = {
            'date': forms.DateInput(attrs={
                'class': 'form-input', 'type': 'date',
                'min': date.today().isoformat()
            }),
            'time': forms.TimeInput(attrs={
                'class': 'form-input', 'type': 'time'
            }),
            'guests': forms.NumberInput(attrs={
                'class': 'form-input', 'min': 1, 'max': 50, 'placeholder': 'Number of guests'
            }),
            'special_request': forms.Textarea(attrs={
                'class': 'form-input', 'rows': 3,
                'placeholder': 'Any dietary restrictions, special occasions...'
            }),
        }
