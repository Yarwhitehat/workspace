from .models import File
from django.dispatch import receiver
from django.db.models.signals import pre_delete

@receiver(pre_delete, sender=File)
def delete_file_from_storage(sender, instance, **kwargs):
    """
    Signal to delete the file from storage when the File model instance is deleted.
    """
    if instance.file:
        instance.file.delete(save=False)



