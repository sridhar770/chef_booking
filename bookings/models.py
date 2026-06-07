from django.db import models
from django.contrib.auth.models import User
from chefs.models import Chef


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending',   'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]

    user            = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    chef            = models.ForeignKey(Chef, on_delete=models.CASCADE, related_name='bookings')
    date            = models.DateField()
    time            = models.TimeField()
    guests          = models.PositiveIntegerField(default=1)
    special_request = models.TextField(blank=True)
    status          = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    total_amount    = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at      = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.chef.name} on {self.date}"

    def save(self, *args, **kwargs):
        # Auto calculate total
        self.total_amount = self.chef.price
        super().save(*args, **kwargs)
