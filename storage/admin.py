from django.contrib import admin
from .models import File

@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    list_display = ('file', 'owner', 'is_public', 'is_free_download', 'created_at')
    search_fields = ('file', 'owner__username', 'description')
    list_filter = ('is_public', 'is_free_download', 'created_at')
# Register your models here.


