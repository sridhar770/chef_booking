from django.urls import path
from . import views

urlpatterns = [
    path('book/<int:chef_id>/',        views.book_chef,      name='book_chef'),
    path('my-bookings/',               views.my_bookings,    name='my_bookings'),
    path('cancel/<int:booking_id>/',   views.cancel_booking, name='cancel_booking'),
]
