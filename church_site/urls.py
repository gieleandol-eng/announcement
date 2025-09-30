from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # This correctly points the root URL (/) to your 'announcements' app.
    path('', include('announcements.urls')), 
    
    # Django Admin Site
    path('admin/', admin.site.urls),
]
