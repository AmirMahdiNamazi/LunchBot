from django.contrib import admin
from .models import AIResponse


@admin.register(AIResponse)
class AIResponseAdmin(admin.ModelAdmin):
    list_display = ('prompt', 'user', 'role', "client", 'date')
    ordering = ('-date',)
    search_fields = ('prompt', 'user__username', 'role', "client")
    list_filter = ('role', 'date', "client")
    readonly_fields = ('user', 'role', 'date',"client")
