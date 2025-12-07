from django.contrib import admin
from account.models import Account




class AccountPanel(admin.ModelAdmin):
    list_display = ("name", "username", "email", "skill")
    ordering = ("skill",)
    list_filter = ()
    fieldsets = ()
    filter_horizontal = ()
    
    
admin.site.register(Account, AccountPanel)