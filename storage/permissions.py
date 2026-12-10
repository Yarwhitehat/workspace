from .models import KeyValue, KeyValuePermissions

def user_can_view(user, key_value):
    if key_value.is_public:
        return True
    if key_value.owner == user:
        return True
    if KeyValuePermissions.objects.filter(key_value=key_value, user=user, can_view=True).exists():
        return True
    return False

def user_can_edit(user, key_value):
    if key_value.owner == user:
        return True
    if KeyValuePermissions.objects.filter(key_value=key_value, user=user, can_edit=True).exists():
        return True
    return False

def user_can_delete(user, key_value):
    if key_value.owner == user:
        return True
    if KeyValuePermissions.objects.filter(key_value=key_value, user=user, can_delete=True).exists():
        return True
    return False