from django import forms
from .models import File, FilePermissions
from django.contrib.auth.models import User
import os

FILE_MAX_SIZE = 30 * 1024 * 1024
ALLOWED_EXTENTIONS = {'.jpg', '.jpeg', '.pdf', '.png', '.webp', '.gif', '.txt', '.zip'}


class FileForm(forms.ModelForm):
    class Meta:
        model = File
        fields = ['file', 'is_public', 'is_free_download', 'description', 'display_file_name']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }
        labels = { 
            'file': 'Upload File',
            'is_public': 'Public',
            'is_free_download': 'Free Download',
            'description': 'Description',
            'display_file_name': 'Display File Name'
        }
    def clean_file(self):
        file = self.cleaned_data['file']
        if file.size > FILE_MAX_SIZE:
            raise forms.ValidationError('too big file')
        extention = os.path.splitext(file.name)[1]
        if extention not in ALLOWED_EXTENTIONS:
            raise forms.ValidationError('error')

        return file





class EditFileForm(forms.ModelForm):
    class Meta:
        model = File
        fields = ['is_public', 'is_free_download', 'description', 'display_file_name']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }
        labels = { 
            'is_public': 'Public',
            'is_free_download': 'Free Download',
            'description': 'Description',
            'display_file_name': 'Display File Name'
        }




class FilePermissionsForm(forms.ModelForm):
    class Meta:
        model = FilePermissions
        fields = ['user', 'can_edit', 'can_view', 'can_delete', 'can_download']

    def __init__(self, *args, owner=None, **kwargs):
        super().__init__(*args, **kwargs)
        if owner:
            self.fields['user'].queryset = User.objects.exclude(id=owner.id)
    def clean(self):
        cleaned_data = super().clean()
        can_edit = cleaned_data.get('can_edit')
        can_view = cleaned_data.get('can_view')
        can_delete = cleaned_data.get('can_delete')
        can_download = cleaned_data.get('can_download')

        if (can_edit or can_delete or can_download) and not can_view:
            raise forms.ValidationError("At least one permission must be selected.")

        return cleaned_data

    

        
        