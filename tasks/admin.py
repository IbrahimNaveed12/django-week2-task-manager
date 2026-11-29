from django.contrib import admin
from .models import Task


# Register Task model with custom admin list options
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'priority', 'due_date', 'done')
    list_filter = ('done', 'priority')
    search_fields = ('title',)
