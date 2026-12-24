from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class File(models.Model):
    file = models.FileField(upload_to='files/%Y/%m/%d/')
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='files', default=1)
    is_public = models.BooleanField(default=False)
    is_free_download = models.BooleanField(default=False)
    description = models.TextField(blank=True, default='')
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)
    original_file_name = models.CharField(max_length=255)
    display_file_name = models.CharField(max_length=255, blank=True, default='')
    size = models.PositiveBigIntegerField(default=0)
    thumbnail = models.ImageField(upload_to='thumbnails/%Y/%m/%d/', blank=True)
    is_image = models.BooleanField(default=False)



    def __str__(self):
        return f"{self.file.name}"

class FilePermissions(models.Model):
    file = models.ForeignKey(File, on_delete=models.CASCADE, related_name='permissions')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='file_permissions')
    can_edit = models.BooleanField(default=False)
    can_view = models.BooleanField(default=True)
    can_delete = models.BooleanField(default=False)
    can_download = models.BooleanField(default=False)
    

    
    class Meta:
        constraints = [ models.UniqueConstraint(fields=['file', 'user'], name='unique_file_user') ]

    def __str__(self):
        return f"Permissions for {self.user.username} on {self.file.file.name}"

    
    