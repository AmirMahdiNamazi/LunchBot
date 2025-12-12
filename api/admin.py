from django.contrib import admin
from .models import AIResponse


@admin.register(AIResponse)
class AIResponseAdmin(admin.ModelAdmin):
    list_display = ('prompt', 'user', 'role', 'date')
    ordering = ('-date',)
    search_fields = ('prompt', 'user__username', 'role')
    list_filter = ('role', 'date')
    readonly_fields = ('date',)
