from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Benefit


@login_required
def benefit_list(request):
    benefits = Benefit.objects.filter(user=request.user)
    return render(request, 'benefits/benefit_list.html', {'benefits': benefits})


@login_required
def apply_benefit(request, benefit_type):
    benefit = Benefit.objects.create(
        user=request.user,
        benefit_type=benefit_type,
        status='PENDING',
        zip_code=request.user.zip_code or '',
        county=request.user.county or ''
    )
    return redirect('benefit_list')


@login_required
def admin_benefits(request):
    if not request.user.is_admin:
        return redirect('dashboard')
    benefits = Benefit.objects.all()
    return render(request, 'benefits/admin_benefits.html', {'benefits': benefits})


@login_required
def update_benefit(request, benefit_id):
    if not request.user.is_admin:
        return redirect('dashboard')
    benefit = get_object_or_404(Benefit, id=benefit_id)
    if request.method == 'POST':
        benefit.balance = request.POST.get('balance', 0)
        benefit.status = request.POST.get('status', 'PENDING')
        benefit.zip_code = request.POST.get('zip_code', '')
        benefit.county = request.POST.get('county', '')
        benefit.save()
        return redirect('admin_benefits')
    return render(request, 'benefits/update_benefit.html', {'benefit': benefit})

