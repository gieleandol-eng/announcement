from django.shortcuts import render, get_object_or_404
# Assuming you have a models.py file with the Announcement model
from .models import Announcement 

def home_view(request):
    # Fetch a few recent announcements for the home page (e.g., last 3)
    # Using 'date_posted' for ordering, and filtering for active announcements
    latest_announcements = Announcement.objects.filter(is_active=True).order_by('-date_posted')[:3]
    
    context = {
        'latest_announcements': latest_announcements,
        'welcome_message': "Welcome to the Youth Camp Announcement Hub!"
    }
    return render(request, 'home.html', context)

def announcement_list_view(request):
    # FIX: Changed invalid field 'date' to the correct field 'date_posted' for ordering.
    # It is best practice to filter for active content in production views.
    announcements = Announcement.objects.filter(is_active=True).order_by('-date_posted')
    
    context = {
        'announcements': announcements,
        'title': 'All Announcements'
    }
    return render(request, 'announcement_list.html', context)


def announcement_detail_view(request, pk):
    # Get the specific announcement by its primary key (pk) or return a 404 error
    announcement = get_object_or_404(Announcement, pk=pk, is_active=True)
    
    context = {
        'announcement': announcement,
        'title': announcement.title
    }
    return render(request, 'announcement_detail.html', context)
