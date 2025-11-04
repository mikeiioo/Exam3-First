from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import EducationalContent, Feedback


@login_required
def content_list(request):
    contents = EducationalContent.objects.filter(is_active=True).order_by('-created_at')
    return render(request, 'content/content_list.html', {'contents': contents})


@login_required
def content_detail(request, content_id):
    content = get_object_or_404(EducationalContent, id=content_id, is_active=True)
    return render(request, 'content/content_detail.html', {'content': content})


@login_required
def admin_content(request):
    if not request.user.is_admin:
        return redirect('dashboard')
    contents = EducationalContent.objects.all().order_by('-created_at')
    return render(request, 'content/admin_content.html', {'contents': contents})


@login_required
def add_content(request):
    if not request.user.is_admin:
        return redirect('dashboard')
    if request.method == 'POST':
        EducationalContent.objects.create(
            title=request.POST.get('title'),
            content=request.POST.get('content'),
            category=request.POST.get('category'),
            file=request.FILES.get('file'),
            is_active=request.POST.get('is_active') == 'on'
        )
        return redirect('admin_content')
    return render(request, 'content/add_content.html')


@login_required
def update_content(request, content_id):
    if not request.user.is_admin:
        return redirect('dashboard')
    content = get_object_or_404(EducationalContent, id=content_id)
    if request.method == 'POST':
        content.title = request.POST.get('title')
        content.content = request.POST.get('content')
        content.category = request.POST.get('category')
        content.is_active = request.POST.get('is_active') == 'on'
        if request.FILES.get('file'):
            content.file = request.FILES.get('file')
        content.save()
        return redirect('admin_content')
    return render(request, 'content/update_content.html', {'content': content})


@login_required
def delete_content(request, content_id):
    if not request.user.is_admin:
        return redirect('dashboard')
    content = get_object_or_404(EducationalContent, id=content_id)
    if request.method == 'POST':
        content.delete()
        return redirect('admin_content')
    return render(request, 'content/delete_content.html', {'content': content})


@login_required
def submit_feedback(request):
    if request.method == 'POST':
        Feedback.objects.create(
            user=request.user,
            feedback_type=request.POST.get('feedback_type'),
            description=request.POST.get('description'),
        )
        return redirect('feedback_submitted')
    return render(request, 'content/submit_feedback.html')


@login_required
def feedback_submitted(request):
    return render(request, 'content/feedback_submitted.html')


@login_required
def admin_feedback(request):
    if not request.user.is_admin:
        return redirect('dashboard')
    feedbacks = Feedback.objects.all().order_by('-created_at')
    return render(request, 'content/admin_feedback.html', {'feedbacks': feedbacks})


@login_required
def update_feedback(request, feedback_id):
    if not request.user.is_admin:
        return redirect('dashboard')
    feedback = get_object_or_404(Feedback, id=feedback_id)
    if request.method == 'POST':
        feedback.status = request.POST.get('status')
        feedback.admin_notes = request.POST.get('admin_notes', '')
        if feedback.status == 'RESOLVED' and not feedback.resolved_at:
            from django.utils import timezone
            feedback.resolved_at = timezone.now()
        feedback.save()
        return redirect('admin_feedback')
    return render(request, 'content/update_feedback.html', {'feedback': feedback})

