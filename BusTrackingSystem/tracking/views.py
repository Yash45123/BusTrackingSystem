from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import GPSLocation
from .forms import GPSLocationForm


# Display all bus locations
def track_bus(request):
    locations = GPSLocation.objects.all()

    return render(request, 'tracking/track_bus.html', {
        'locations': locations
    })


# Add GPS Location
def add_location(request):
    if request.method == 'POST':
        form = GPSLocationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('track_bus')

    else:
        form = GPSLocationForm()

    return render(request, 'tracking/add_location.html', {
        'form': form
    })


# Update GPS Location
def edit_location(request, id):
    location = get_object_or_404(GPSLocation, id=id)

    if request.method == 'POST':
        form = GPSLocationForm(request.POST, instance=location)

        if form.is_valid():
            form.save()
            return redirect('track_bus')

    else:
        form = GPSLocationForm(instance=location)

    return render(request, 'tracking/edit_location.html', {
        'form': form
    })


# Delete GPS Location
def delete_location(request, id):
    location = get_object_or_404(GPSLocation, id=id)

    if request.method == 'POST':
        location.delete()
        return redirect('track_bus')

    return render(request, 'tracking/delete_location.html', {
        'location': location
    })


# View Single Bus Location
def location_detail(request, id):
    location = get_object_or_404(GPSLocation, id=id)

    return render(request, 'tracking/location_detail.html', {
        'location': location
    })