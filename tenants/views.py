from django.shortcuts import render, redirect
from .models import Tenant
from django import forms
from django.contrib.auth.decorators import login_required

class TenantForm(forms.ModelForm):
    class Meta:
        model = Tenant
        fields = ['name', 'house_number', 'phone_number', 'rent_amount', 'amount_paid']
@login_required
def tenant_list(request):
    tenants = Tenant.objects.all()
    return render(request, 'tenants/tenant_list.html', {'tenants': tenants})
@login_required
def tenant_create(request):
    if request.method == 'POST':
        form = TenantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tenant_list')
    else:
        form = TenantForm()
    return render(request, 'tenants/tenant_form.html', {'form': form})
@login_required
def tenant_update(request, pk):
    tenant = Tenant.objects.get(pk=pk)
    if request.method == 'POST':
        form = TenantForm(request.POST, instance=tenant)
        if form.is_valid():
            form.save()
            return redirect('tenant_list')
    else:
        form = TenantForm(instance=tenant)
    return render(request, 'tenants/tenant_form.html', {'form': form})
@login_required
def tenant_delete(request, pk):
    tenant = Tenant.objects.get(pk=pk)
    if request.method == 'POST':
        tenant.delete()
        return redirect('tenant_list')
    return render(request, 'tenants/tenant_confirm_delete.html', {'tenant': tenant})

@login_required
def set_rent_all(request):
    if request.method == 'POST':
        new_rent = request.POST.get('rent_amount')
        Tenant.objects.all().update(rent_amount=new_rent)
        return redirect('tenant_list')
    return render(request, 'tenants/set_rent.html')