from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Chef, Cuisine
from .forms import ChefProfileForm


def home(request):
    chefs = Chef.objects.filter(status='approved', available=True).prefetch_related('cuisine')

    # Search
    query = request.GET.get('q', '')
    if query:
        chefs = chefs.filter(
            Q(name__icontains=query) |
            Q(cuisine__name__icontains=query) |
            Q(city__icontains=query) |
            Q(description__icontains=query)
        ).distinct()

    # Cuisine filter
    cuisine_id = request.GET.get('cuisine', '')
    if cuisine_id:
        chefs = chefs.filter(cuisine__id=cuisine_id)

    # Price filter
    max_price = request.GET.get('max_price', '')
    if max_price:
        chefs = chefs.filter(price__lte=max_price)

    cuisines = Cuisine.objects.all()

    context = {
        'chefs': chefs,
        'cuisines': cuisines,
        'query': query,
        'selected_cuisine': cuisine_id,
        'max_price': max_price,
        'total_chefs': Chef.objects.filter(status='approved').count(),
    }
    return render(request, 'chefs/home.html', context)


def chef_detail(request, pk):
    chef = get_object_or_404(Chef, pk=pk, status='approved')
    # Other chefs for suggestions
    other_chefs = Chef.objects.filter(status='approved', available=True).exclude(pk=pk)[:4]
    context = {'chef': chef, 'other_chefs': other_chefs}
    return render(request, 'chefs/chef_detail.html', context)


@login_required(login_url='/login/')
def become_chef(request):
    # If already a chef, go to edit
    try:
        chef = request.user.chef_profile
        return redirect('edit_chef')
    except Chef.DoesNotExist:
        pass

    if request.method == 'POST':
        form = ChefProfileForm(request.POST, request.FILES)
        if form.is_valid():
            chef = form.save(commit=False)
            chef.user = request.user
            chef.status = 'pending'
            chef.save()
            form.save_m2m()
            messages.success(request, '🎉 Chef profile submitted! Waiting for admin approval.')
            return redirect('profile')
    else:
        form = ChefProfileForm()
    return render(request, 'chefs/become_chef.html', {'form': form})


@login_required(login_url='/login/')
def edit_chef(request):
    chef = get_object_or_404(Chef, user=request.user)
    if request.method == 'POST':
        form = ChefProfileForm(request.POST, request.FILES, instance=chef)
        if form.is_valid():
            form.save()
            messages.success(request, 'Chef profile updated! ✅')
            return redirect('profile')
    else:
        form = ChefProfileForm(instance=chef)
    return render(request, 'chefs/become_chef.html', {'form': form, 'edit': True})
