from django import forms
from .models import KeyValue, KeyValuePermissions
from django.contrib.auth.models import User

class KeyValueForm(forms.ModelForm):
    class Meta:
        model = KeyValue
        fields = ['key', 'value', 'is_public']
        widgets = {
            'key': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter key'}),
            'value': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter value', 'rows': 5}),
        }

    def __init__(self, *args, **kwargs):
        self.owner = kwargs.pop('owner', None)
        super().__init__(*args, **kwargs)
        

    def clean_key(self):
        key = self.cleaned_data.get('key')
        existing = KeyValue.objects.filter(key=key, owner=self.owner)
        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise forms.ValidationError("This key already exists for this user.")
        return key
    
class KeyValuePermissionForm(forms.ModelForm):
    class Meta:
        model = KeyValuePermissions
        fields = ['user', 'can_edit', 'can_view', 'can_delete']
    def __init__ (self, *args, owner=None, **kwargs):
        super().__init__(*args, **kwargs)
        if owner:
            self.fields['user'].queryset = User.objects.exclude(pk=owner.pk)

    def clean(self):
        cleaned_data = super().clean()
        can_edit = cleaned_data.get('can_edit')
        can_view = cleaned_data.get('can_view')
        can_delete = cleaned_data.get('can_delete')

        if (can_edit or can_delete) and not can_view:
            raise forms.ValidationError("A user cannot have edit permissions without view permissions.")
        return cleaned_data
    

    

        
        