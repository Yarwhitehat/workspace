from django.contrib.auth.models import User
from django.db import models

# Create your models here.
class KeyValue (models.Model):
    key = models.CharField(max_length=255)
    value = models.TextField()

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='key_values', default=1)
    is_public = models.BooleanField(default=False)

    class Meta:
        constraints = [ models.UniqueConstraint(fields=['key', 'owner'], name='unique_key_owner') ]




    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.key}: {self.value}"


class KeyValuePermissions(models.Model):
    key_value = models.ForeignKey(KeyValue, on_delete=models.CASCADE, related_name='permissions')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='key_value_permissions')
    can_edit = models.BooleanField(default=False)
    can_view = models.BooleanField(default=True)
    can_delete = models.BooleanField(default=False)
    
    class Meta:
        constraints = [ models.UniqueConstraint(fields=['key_value', 'user'], name='unique_key_value_user') ]

    def __str__(self):
        return f"Permissions for {self.user.username} on {self.key_value.key}"

    