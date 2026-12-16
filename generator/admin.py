from django.contrib import admin
from .models import QueryHistory

@admin.register(QueryHistory)
class QueryHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'question', 'created_at')
    search_fields = ('question', 'generated_sql', 'user__username')
    list_filter = ('created_at',)