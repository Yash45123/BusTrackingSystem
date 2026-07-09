from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Notification
from .forms import NotificationForm


# Display all notifications
def notification_list(request):
    notifications = Notification.objects.all().order_by('-created_at')

    return render(request, 'notifications/notification_list.html', {
        'notifications': notifications
    })


# Add Notification
def add_notification(request):
    if request.method == 'POST':
        form = NotificationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('notification_list')

    else:
        form = NotificationForm()

    return render(request, 'notifications/add_notification.html', {
        'form': form
    })


# Edit Notification
def edit_notification(request, id):
    notification = get_object_or_404(Notification, id=id)

    if request.method == 'POST':
        form = NotificationForm(request.POST, instance=notification)

        if form.is_valid():
            form.save()
            return redirect('notification_list')

    else:
        form = NotificationForm(instance=notification)

    return render(request, 'notifications/edit_notification.html', {
        'form': form
    })


# Delete Notification
def delete_notification(request, id):
    notification = get_object_or_404(Notification, id=id)

    if request.method == 'POST':
        notification.delete()
        return redirect('notification_list')

    return render(request, 'notifications/delete_notification.html', {
        'notification': notification
    })


# Notification Details
def notification_detail(request, id):
    notification = get_object_or_404(Notification, id=id)

    return render(request, 'notifications/notification_detail.html', {
        'notification': notification
    })