from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Complaint
from .forms import ComplaintForm


# Display all complaints
def complaint_list(request):
    complaints = Complaint.objects.all().order_by('-id')

    return render(request, 'complaints/complaint_list.html', {
        'complaints': complaints
    })


# Add Complaint
def add_complaint(request):
    if request.method == 'POST':
        form = ComplaintForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('complaint_list')

    else:
        form = ComplaintForm()

    return render(request, 'complaints/add_complaint.html', {
        'form': form
    })


# View Complaint Details
def complaint_detail(request, id):
    complaint = get_object_or_404(Complaint, id=id)

    return render(request, 'complaints/complaint_detail.html', {
        'complaint': complaint
    })


# Edit Complaint
def edit_complaint(request, id):
    complaint = get_object_or_404(Complaint, id=id)

    if request.method == 'POST':
        form = ComplaintForm(request.POST, instance=complaint)

        if form.is_valid():
            form.save()
            return redirect('complaint_list')

    else:
        form = ComplaintForm(instance=complaint)

    return render(request, 'complaints/edit_complaint.html', {
        'form': form
    })


# Delete Complaint
def delete_complaint(request, id):
    complaint = get_object_or_404(Complaint, id=id)

    if request.method == 'POST':
        complaint.delete()
        return redirect('complaint_list')

    return render(request, 'complaints/delete_complaint.html', {
        'complaint': complaint
    })