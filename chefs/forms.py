from django import forms
from .models import Chef, Cuisine


class ChefProfileForm(forms.ModelForm):
    class Meta:
        model = Chef
        fields = ['name', 'photo', 'cuisine', 'experience', 'price', 'description', 'city', 'available']
        widgets = {
            'name':        forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Your full name'}),
            'photo':       forms.FileInput(attrs={'class': 'form-input'}),
            'cuisine':     forms.CheckboxSelectMultiple(),
            'experience':  forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Years of experience', 'min': 0}),
            'price':       forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '₹ per booking', 'min': 0}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'rows': 4, 'placeholder': 'Describe your cooking style, specialties...'}),
            'city':        forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Hyderabad'}),
            'available':   forms.CheckboxInput(attrs={'class': 'form-check'}),
        }
        labels = {
            'price': 'Price per Booking (₹)',
            'available': 'Available for bookings',
        }
