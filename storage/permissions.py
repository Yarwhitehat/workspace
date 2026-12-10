from .models import File, FilePermissions

def user_can_view(user, file):
    if file.is_public:
        return True
    if file.owner == user:
        return True
    if FilePermissions.objects.filter(file=file, user=user, can_view=True).exists():
        return True
    return False

def user_can_edit(user, file):
    if file.owner == user:
        return True
    if FilePermissions.objects.filter(file=file, user=user, can_edit=True).exists():
        return True
    return False

def user_can_delete(user, file):
    if file.owner == user:
        return True
    if FilePermissions.objects.filter(file=file, user=user, can_delete=True).exists():
        return True
    return False

def user_can_download(user, file):  
    if file.is_free_download:
        return True
    if file.owner == user:
        return True
    if FilePermissions.objects.filter(file=file, user=user, can_download=True).exists():
        return True
    return False

