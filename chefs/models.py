from django.db import models
from django.contrib.auth.models import User


class Cuisine(models.Model):
    name = models.CharField(max_length=100)
    emoji = models.CharField(max_length=10, default='🍽️')

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Chef(models.Model):
    STATUS_CHOICES = [
        ('pending',  'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    user       = models.OneToOneField(User, on_delete=models.CASCADE, related_name='chef_profile')
    name       = models.CharField(max_length=150)
    photo      = models.ImageField(upload_to='chefs/', blank=True, null=True)
    cuisine    = models.ManyToManyField(Cuisine, related_name='chefs')
    experience = models.PositiveIntegerField(help_text='Years of experience')
    price      = models.DecimalField(max_digits=8, decimal_places=2, help_text='Price per booking (₹)')
    rating     = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
    description = models.TextField()
    city       = models.CharField(max_length=100, default='Hyderabad')
    available  = models.BooleanField(default=True)
    status     = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.status})"

    @property
    def star_range(self):
        return range(1, 6)

    @property
    def filled_stars(self):
        return range(int(self.rating))

    @property
    def empty_stars(self):
        return range(5 - int(self.rating))
