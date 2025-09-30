from django.urls import path
from . import views

# Define the application namespace
app_name = 'announcements'

urlpatterns = [
    # Home Page (accessible at the app root, e.g., http://127.0.0.1:8000/)
    path('', views.home_view, name='home'),

    # List of all announcements
    # The name is now 'announcement_list' to match the template reference
    path('announcements/', views.announcement_list_view, name='announcement_list'),

    # Detail view for a specific announcement (e.g., /announcements/5/)
    path('announcements/<int:pk>/', views.announcement_detail_view, name='announcement_detail'),
]
