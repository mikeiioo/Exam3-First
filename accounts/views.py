from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import EligibilityQuiz, User
from .forms import EligibilityQuizForm, UserRegistrationForm
from benefits.models import Benefit
from stores.models import Store


def home(request):
    return render(request, 'accounts/home.html')


def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def dashboard(request):
    if request.user.is_admin:
        return redirect('admin_dashboard')
    
    quiz = EligibilityQuiz.objects.filter(user=request.user).first()
    return render(request, 'accounts/dashboard.html', {'quiz': quiz})


@login_required
def admin_dashboard(request):
    if not request.user.is_admin:
        return redirect('dashboard')
    total_users = User.objects.filter(is_admin=False).count()
    total_stores = Store.objects.count()
    total_benefits = Benefit.objects.count()
    active_benefits = Benefit.objects.filter(status='ACTIVE').count()
    
    snap_count = Benefit.objects.filter(benefit_type='SNAP').count()
    wic_count = Benefit.objects.filter(benefit_type='WIC').count()
    ebt_cash_count = Benefit.objects.filter(benefit_type='EBT_CASH').count()
    
    context = {
        'total_users': total_users,
        'total_stores': total_stores,
        'total_benefits': total_benefits,
        'active_benefits': active_benefits,
        'snap_count': snap_count,
        'wic_count': wic_count,
        'ebt_cash_count': ebt_cash_count,
    }
    return render(request, 'accounts/admin_dashboard.html', context)


@login_required
def eligibility_quiz(request):
    if request.method == 'POST':
        form = EligibilityQuizForm(request.POST)
        if form.is_valid():
            quiz = form.save(commit=False)
            quiz.user = request.user
            
            monthly_income = quiz.monthly_income
            household_size = quiz.household_size
            income_limit = household_size * 1300
            
            quiz.snap_eligible = monthly_income <= income_limit
            quiz.wic_eligible = (quiz.is_pregnant or quiz.has_children) and monthly_income <= income_limit * 1.5
            quiz.ebt_cash_eligible = monthly_income <= income_limit * 0.8
            
            quiz.save()
            return redirect('quiz_results', quiz_id=quiz.id)
    else:
        form = EligibilityQuizForm()
    return render(request, 'accounts/eligibility_quiz.html', {'form': form})


@login_required
def quiz_results(request, quiz_id):
    quiz = EligibilityQuiz.objects.get(id=quiz_id, user=request.user)
    return render(request, 'accounts/quiz_results.html', {'quiz': quiz})
