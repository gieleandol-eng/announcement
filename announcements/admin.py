from django.contrib import admin
from .models import Announcement # Import the model from the correct location

# Register the model to make it visible and editable in the admin interface.
admin.site.register(Announcement)
