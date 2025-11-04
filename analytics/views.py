from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum, Q, Avg
from django.utils import timezone
from datetime import timedelta
from accounts.models import User, EligibilityQuiz
from benefits.models import Benefit


@login_required
def usage_metrics_by_area(request):
    if not request.user.is_admin:
        return redirect('dashboard')
    
    zip_code = request.GET.get('zip_code', '')
    county = request.GET.get('county', '')
    
    benefits_query = Benefit.objects.all()
    if zip_code:
        benefits_query = benefits_query.filter(zip_code=zip_code)
    if county:
        benefits_query = benefits_query.filter(county__icontains=county)
    
    by_zip = Benefit.objects.values('zip_code').annotate(
        count=Count('id'),
        total_balance=Sum('balance')
    ).filter(zip_code__isnull=False).exclude(zip_code='').order_by('-count')[:20]
    
    by_county = Benefit.objects.values('county').annotate(
        count=Count('id'),
        total_balance=Sum('balance')
    ).filter(county__isnull=False).exclude(county='').order_by('-count')[:20]
    
    by_type_zip = Benefit.objects.values('benefit_type', 'zip_code').annotate(
        count=Count('id')
    ).filter(zip_code__isnull=False).exclude(zip_code='')
    
    by_type_county = Benefit.objects.values('benefit_type', 'county').annotate(
        count=Count('id')
    ).filter(county__isnull=False).exclude(county='')
    
    by_benefit_type = Benefit.objects.values('benefit_type').annotate(
        count=Count('id')
    )
    
    context = {
        'by_zip': by_zip,
        'by_county': by_county,
        'by_type_zip': by_type_zip,
        'by_type_county': by_type_county,
        'by_benefit_type': by_benefit_type,
        'selected_zip': zip_code,
        'selected_county': county,
    }
    return render(request, 'analytics/usage_metrics.html', context)


@login_required
def program_participation(request):
    if not request.user.is_admin:
        return redirect('dashboard')
    
    quizzes = EligibilityQuiz.objects.all()
    
    age_ranges = [
        {'label': '18-25', 'count': quizzes.filter(age__gte=18, age__lte=25).count()},
        {'label': '26-35', 'count': quizzes.filter(age__gte=26, age__lte=35).count()},
        {'label': '36-45', 'count': quizzes.filter(age__gte=36, age__lte=45).count()},
        {'label': '46-55', 'count': quizzes.filter(age__gte=46, age__lte=55).count()},
        {'label': '56+', 'count': quizzes.filter(age__gte=56).count()},
    ]
    
    income_ranges = [
        {'label': '$0-500', 'count': quizzes.filter(monthly_income__gte=0, monthly_income__lte=500).count()},
        {'label': '$501-1000', 'count': quizzes.filter(monthly_income__gte=501, monthly_income__lte=1000).count()},
        {'label': '$1001-1500', 'count': quizzes.filter(monthly_income__gte=1001, monthly_income__lte=1500).count()},
        {'label': '$1501-2000', 'count': quizzes.filter(monthly_income__gte=1501, monthly_income__lte=2000).count()},
        {'label': '$2001+', 'count': quizzes.filter(monthly_income__gte=2001).count()},
    ]
    
    household_sizes = quizzes.values('household_size').annotate(
        count=Count('id')
    ).order_by('household_size')
    
    avg_age = quizzes.aggregate(avg=Avg('age'))['avg'] or 0
    avg_income = quizzes.aggregate(avg=Avg('monthly_income'))['avg'] or 0
    avg_household = quizzes.aggregate(avg=Avg('household_size'))['avg'] or 0
    
    context = {
        'age_ranges': age_ranges,
        'income_ranges': income_ranges,
        'household_sizes': household_sizes,
        'avg_age': round(avg_age, 1),
        'avg_income': round(float(avg_income), 2),
        'avg_household': round(avg_household, 1),
        'total_applicants': quizzes.count(),
    }
    return render(request, 'analytics/program_participation.html', context)


@login_required
def program_effectiveness(request):
    if not request.user.is_admin:
        return redirect('dashboard')
    
    county = request.GET.get('county', '')
    months = int(request.GET.get('months', 6))
    
    end_date = timezone.now()
    start_date = end_date - timedelta(days=30 * months)
    
    benefits_query = Benefit.objects.filter(applied_at__gte=start_date)
    
    if county:
        benefits_query = benefits_query.filter(county__icontains=county)
    
    by_county_time = benefits_query.values('county', 'applied_at__year', 'applied_at__month').annotate(
        count=Count('id'),
        approved=Count('id', filter=Q(status='ACTIVE')),
        total_balance=Sum('balance')
    ).filter(county__isnull=False).exclude(county='').order_by('county', 'applied_at__year', 'applied_at__month')
    
    by_county_summary = benefits_query.values('county').annotate(
        total_applications=Count('id'),
        approved=Count('id', filter=Q(status='ACTIVE')),
        pending=Count('id', filter=Q(status='PENDING')),
        total_balance=Sum('balance')
    ).filter(county__isnull=False).exclude(county='').order_by('-total_applications')
    
    all_counties = Benefit.objects.values('county').distinct().filter(
        county__isnull=False
    ).exclude(county='').order_by('county')
    
    context = {
        'by_county_time': by_county_time,
        'by_county_summary': by_county_summary,
        'all_counties': all_counties,
        'selected_county': county,
        'months': months,
    }
    return render(request, 'analytics/program_effectiveness.html', context)

