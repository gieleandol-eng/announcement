from django.db import models

class Announcement(models.Model):
    """
    Model to store church/youth camp announcements.
    """
    title = models.CharField(max_length=200)
    
    # A short summary for the list view
    summary = models.TextField(
        help_text="A short summary for the announcement list."
    )
    
    # The main, longer content that will be toggled
    full_content = models.TextField(
        help_text="The detailed content for the read-more toggle."
    )
    
    # Example fields for context
    date_posted = models.DateTimeField(auto_now_add=True)
    event_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        """Returns the URL for the detail page."""
        # Django's reverse function is preferred, but for this minimal example, 
        # we can hardcode the route based on the app's urls.py
        return f'/announcements/{self.id}/'
