from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Store


@login_required
def map_view(request):
    from django.conf import settings
    stores = Store.objects.all()
    return render(request, 'stores/map.html', {
        'stores': stores,
        'GOOGLE_MAPS_API_KEY': settings.GOOGLE_MAPS_API_KEY
    })


@login_required
def store_json(request):
    stores = Store.objects.all()
    data = [{
        'id': store.id,
        'name': store.name,
        'address': store.address,
        'lat': float(store.latitude),
        'lng': float(store.longitude),
        'accepts_snap': store.accepts_snap,
        'accepts_wic': store.accepts_wic,
        'accepts_ebt_cash': store.accepts_ebt_cash,
    } for store in stores]
    return JsonResponse({'stores': data})


@login_required
def admin_stores(request):
    if not request.user.is_admin:
        return redirect('dashboard')
    stores = Store.objects.all()
    return render(request, 'stores/admin_stores.html', {'stores': stores})


@login_required
def add_store(request):
    if not request.user.is_admin:
        return redirect('dashboard')
    if request.method == 'POST':
        Store.objects.create(
            name=request.POST.get('name'),
            address=request.POST.get('address'),
            latitude=request.POST.get('latitude'),
            longitude=request.POST.get('longitude'),
            accepts_snap=request.POST.get('accepts_snap') == 'on',
            accepts_wic=request.POST.get('accepts_wic') == 'on',
            accepts_ebt_cash=request.POST.get('accepts_ebt_cash') == 'on',
            phone=request.POST.get('phone', ''),
        )
        return redirect('admin_stores')
    return render(request, 'stores/add_store.html')


@login_required
def update_store(request, store_id):
    if not request.user.is_admin:
        return redirect('dashboard')
    store = get_object_or_404(Store, id=store_id)
    if request.method == 'POST':
        store.name = request.POST.get('name')
        store.address = request.POST.get('address')
        store.latitude = request.POST.get('latitude')
        store.longitude = request.POST.get('longitude')
        store.accepts_snap = request.POST.get('accepts_snap') == 'on'
        store.accepts_wic = request.POST.get('accepts_wic') == 'on'
        store.accepts_ebt_cash = request.POST.get('accepts_ebt_cash') == 'on'
        store.phone = request.POST.get('phone', '')
        store.save()
        return redirect('admin_stores')
    return render(request, 'stores/update_store.html', {'store': store})


@login_required
def delete_store(request, store_id):
    if not request.user.is_admin:
        return redirect('dashboard')
    store = get_object_or_404(Store, id=store_id)
    if request.method == 'POST':
        store.delete()
        return redirect('admin_stores')
    return render(request, 'stores/delete_store.html', {'store': store})

