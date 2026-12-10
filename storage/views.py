from django.shortcuts import render, redirect, get_object_or_404
from storage.models import KeyValue, KeyValuePermissions
from storage.forms import KeyValueForm, KeyValuePermissionForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.db.models import Q, Exists, OuterRef
from storage.permissions import user_can_delete, user_can_view, user_can_edit
from django.views.decorators.http import require_POST

@login_required
# Create your views here.
def index(request):
    permissions = KeyValuePermissions.objects.filter(user=request.user, key_value = OuterRef('pk'))
    key_values = KeyValue.objects.annotate(
        has_permission=Exists(permissions.filter(can_view=True)),
        has_denied_permissions=Exists(permissions.filter(can_view=False))

    ). filter(Q(owner=request.user) | Q(has_permission=True) | (Q(is_public=True) & Q(has_denied_permissions=False))).distinct().order_by('-created_at')
    

    query = request.GET.get('query','')
    form = KeyValueForm(owner=request.user)

    if query:
        key_values = key_values.filter(key__icontains=query)
    if request.method == 'POST':
        form = KeyValueForm(request.POST, owner=request.user)
        if form.is_valid():
            key_value = form.save(commit=False)
            key_value.owner = request.user
            key_value.save()
            return redirect('index') 

    context = {
        'key_values': key_values,
        'form': form,
        'query': query 
    }




    
    
    return render(request, 'storage/index.html', context)

def detail(request, pk):
    key_value = get_object_or_404(KeyValue, pk=pk)
    if not user_can_view(request.user, key_value):
        return HttpResponseForbidden("You do not have permission to view this key-value pair.")
    context = {
        'key_value': key_value,
        'user_can_edit': user_can_edit(request.user, key_value),
        'user_can_delete': user_can_delete(request.user, key_value)
    }
    return render(request, 'storage/detail.html', context)

@login_required
def edit(request, pk):
    key_value = get_object_or_404(KeyValue, pk=pk)
    if not user_can_edit(request.user, key_value):
        return HttpResponseForbidden("You do not have permission to edit this key-value pair.")
    
    if request.method == 'POST':
        form = KeyValueForm(request.POST, instance=key_value, owner=request.user)
        if form.is_valid():
            form.save()
            return redirect('detail', pk=pk)
    else:
        form = KeyValueForm(instance=key_value, owner=request.user)

    context = {
        'form': form,
        'key_value': key_value
    }
    return render(request, 'storage/edit.html', context)

@login_required
@require_POST
def delete(request, pk):
    key_value = get_object_or_404(KeyValue, pk=pk)
    if not user_can_delete(request.user, key_value):
        return HttpResponseForbidden("You do not have permission to delete this key-value pair.")
    key_value.delete()
    return redirect('index')

@login_required
def manage_permissions(request, pk):
    key_value = get_object_or_404(KeyValue, pk=pk)
    if key_value.owner != request.user:
        return HttpResponseForbidden("You do not have permission to manage permissions for this key-value pair.")
    form = KeyValuePermissionForm(owner=request.user)
    if request.method == 'POST':
        user_id = request.POST.get('user')
        existing_permission = KeyValuePermissions.objects.filter(key_value=key_value, user_id=user_id).first()

        form = KeyValuePermissionForm(request.POST, owner=request.user, instance=existing_permission) 


        if form.is_valid():
            permission = form.save(commit=False)
            permission.key_value = key_value
            permission.save()
            return redirect('manage_permissions', pk=pk)

    permissions = key_value.permissions.select_related('user')
    context = {
        'key_value': key_value,
        'permissions': permissions,
        'form': form
    }
    return render(request, 'storage/manage_permissions.html', context)


