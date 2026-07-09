from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Route
from .forms import RouteForm


# Display all routes
def route_list(request):
    routes = Route.objects.all()
    return render(request, 'routes/route_list.html', {
        'routes': routes
    })


# Add a new route
def add_route(request):
    if request.method == 'POST':
        form = RouteForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('route_list')

    else:
        form = RouteForm()

    return render(request, 'routes/add_route.html', {
        'form': form
    })


# Update Route
def edit_route(request, id):
    route = get_object_or_404(Route, id=id)

    if request.method == 'POST':
        form = RouteForm(request.POST, instance=route)

        if form.is_valid():
            form.save()
            return redirect('route_list')

    else:
        form = RouteForm(instance=route)

    return render(request, 'routes/edit_route.html', {
        'form': form
    })


# Delete Route
def delete_route(request, id):
    route = get_object_or_404(Route, id=id)

    if request.method == 'POST':
        route.delete()
        return redirect('route_list')

    return render(request, 'routes/delete_route.html', {
        'route': route
    })


# View Route Details
def route_detail(request, id):
    route = get_object_or_404(Route, id=id)

    return render(request, 'routes/route_detail.html', {
        'route': route
    })