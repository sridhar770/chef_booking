from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from chefs.models import Chef
from .models import Booking
from .forms import BookingForm


@login_required(login_url='/login/')
def book_chef(request, chef_id):
    chef = get_object_or_404(Chef, pk=chef_id, status='approved', available=True)

    # Prevent chef from booking themselves
    if hasattr(request.user, 'chef_profile') and request.user.chef_profile == chef:
        messages.error(request, "You can't book yourself!")
        return redirect('chef_detail', pk=chef_id)

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.chef = chef
            booking.save()
            messages.success(request, f'🎉 Booking confirmed with {chef.name}!')
            return redirect('my_bookings')
    else:
        form = BookingForm()

    return render(request, 'bookings/book_chef.html', {'chef': chef, 'form': form})


@login_required(login_url='/login/')
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).select_related('chef')
    return render(request, 'bookings/my_bookings.html', {'bookings': bookings})


@login_required(login_url='/login/')
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)
    if booking.status == 'pending':
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled.')
    else:
        messages.error(request, 'This booking cannot be cancelled.')
    return redirect('my_bookings')
