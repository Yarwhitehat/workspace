from django.shortcuts import render, redirect, get_object_or_404
from storage.models import File, FilePermissions
from storage.forms import FileForm, FilePermissionsForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.db.models import Q, Exists, OuterRef
from storage.permissions import user_can_delete, user_can_download, user_can_view, user_can_edit
from django.views.decorators.http import require_POST

@login_required
# Create your views here.
def index(request):
    permissions = FilePermissions.objects.filter(user=request.user, file = OuterRef('pk'))
    files = File.objects.annotate(
        has_permission=Exists(permissions.filter(can_view=True)),
        has_denied_permissions=Exists(permissions.filter(can_view=False))

    ). filter(Q(owner=request.user) | Q(has_permission=True) | (Q(is_public=True) & Q(has_denied_permissions=False))).distinct().order_by('-created_at')
    

    query = request.GET.get('query','')
    form = FileForm()

    if query:
        files = files.filter(original_file_name__icontains=query)
    if request.method == 'POST':
        form = FileForm(request.POST, request.FILES)
        if form.is_valid():
            file = form.save(commit=False)
            file.owner = request.user
            file.original_file_name = request.FILES['file'].name
            file.save()
            return redirect('index') 

    context = {
        'files': files,
        'form': form,
        'query': query 
    }


    
    
    return render(request, 'storage/index.html', context)

def detail(request, pk):
    file = get_object_or_404(File, pk=pk)
    if not user_can_view(request.user, file):
        return HttpResponseForbidden("You do not have permission to view this file.")
    context = {
        'file': file,
        'user_can_edit': user_can_edit(request.user, file),
        'user_can_delete': user_can_delete(request.user, file),
        'can_download': user_can_download(request.user, file)
    }
    return render(request, 'storage/detail.html', context)

@login_required
def edit(request, pk):
    file = get_object_or_404(File, pk=pk)
    if not user_can_edit(request.user, file):
        return HttpResponseForbidden("You do not have permission to edit this file.")
    
    if request.method == 'POST':
        form = FileForm(request.POST, request.FILES, instance=file)
        if form.is_valid():
            form.save()
            return redirect('detail', pk=pk)
    else:
        form = FileForm(instance=file)

    context = {
        'form': form,
        'file': file
    }
    return render(request, 'storage/edit.html', context)

@login_required
@require_POST
def delete(request, pk):
    file = get_object_or_404(File, pk=pk)
    if not user_can_delete(request.user, file):
        return HttpResponseForbidden("You do not have permission to delete this file.")
    file.delete()
    return redirect('index')

@login_required
def manage_permissions(request, pk):
    file = get_object_or_404(File, pk=pk)
    if file.owner != request.user:
        return HttpResponseForbidden("You do not have permission to manage permissions for this file.")
    form = FilePermissionsForm(owner=request.user)
    if request.method == 'POST':
        user_id = request.POST.get('user')
        existing_permission = FilePermissions.objects.filter(file=file, user_id=user_id).first()

        form = FilePermissionsForm(request.POST, owner=request.user, instance=existing_permission) 


        if form.is_valid():
            permission = form.save(commit=False)
            permission.file = file
            permission.save()
            return redirect('manage_permissions', pk=pk)

    permissions = file.permissions.select_related('user')
    context = {
        'file': file,
        'permissions': permissions,
        'form': form
    }
    return render(request, 'storage/manage_permissions.html', context)


