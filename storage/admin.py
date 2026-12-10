from django.contrib import admin
from .models import KeyValue

@admin.register(KeyValue)
class KeyValueAdmin(admin.ModelAdmin):
    list_display = ('key', 'value', 'owner', 'created_at')
    search_fields = ('key', 'value', 'owner__username')
    list_filter = ('created_at',)
# Register your models here.
