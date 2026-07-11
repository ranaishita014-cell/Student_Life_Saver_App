from django.contrib import admin
from .models import Note

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'uploaded_at')
    search_fields = ('title', 'subject')
    list_filter = ('subject','title')
