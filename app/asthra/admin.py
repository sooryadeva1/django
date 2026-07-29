from django.contrib import admin

from .models import CommandLog


@admin.register(CommandLog)
class CommandLogAdmin(admin.ModelAdmin):
    list_display = ('command', 'agent', 'created_at')
    list_filter = ('agent',)
    search_fields = ('command', 'output')
