from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import Meeting

admin.site.site_header = "Prime Layer Solutions Admin"

@admin.register(Meeting)
class MeetingAdmin(admin.ModelAdmin):
    # 1. This adds the columns to the table
    list_display = ('title', 'date', 'secretary_name', 'view_online_link')

    # 2. This creates the link
    def view_online_link(self, obj):
        # We use the hardcoded path to be 100% sure it hits the right spot
        return format_html('<a href="/meetings/{}/" target="_blank" style="color: #4f46e5; font-weight: bold;">👁️ View Online</a>', obj.pk)

    # 3. This gives the column a nice name
    view_online_link.short_description = "Online View"
