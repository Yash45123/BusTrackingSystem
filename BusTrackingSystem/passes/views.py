from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Pass
from .forms import PassForm


# Display all bus passes
def pass_list(request):
    passes = Pass.objects.all()
    return render(request, 'passes/pass_list.html', {
        'passes': passes
    })


# Apply for a new bus pass
def apply_pass(request):
    if request.method == 'POST':
        form = PassForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('pass_list')

    else:
        form = PassForm()

    return render(request, 'passes/apply_pass.html', {
        'form': form
    })


# View pass details
def pass_detail(request, id):
    bus_pass = get_object_or_404(Pass, id=id)

    return render(request, 'passes/pass_detail.html', {
        'bus_pass': bus_pass
    })


# Edit bus pass
def edit_pass(request, id):
    bus_pass = get_object_or_404(Pass, id=id)

    if request.method == 'POST':
        form = PassForm(request.POST, instance=bus_pass)

        if form.is_valid():
            form.save()
            return redirect('pass_list')

    else:
        form = PassForm(instance=bus_pass)

    return render(request, 'passes/edit_pass.html', {
        'form': form
    })


# Delete bus pass
def delete_pass(request, id):
    bus_pass = get_object_or_404(Pass, id=id)

    if request.method == 'POST':
        bus_pass.delete()
        return redirect('pass_list')

    return render(request, 'passes/delete_pass.html', {
        'bus_pass': bus_pass
    })