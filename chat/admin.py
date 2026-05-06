from django.contrib import admin
from .models import Message


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('sender', 'content', 'created_at')
    search_fields = ('sender', 'content')
    list_filter = ('sender', 'created_at')