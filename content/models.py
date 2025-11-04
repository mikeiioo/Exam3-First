from django.db import models
from accounts.models import User


class EducationalContent(models.Model):
    CATEGORY_CHOICES = [
        ('NUTRITION', 'Nutrition'),
        ('BUDGETING', 'Budgeting'),
        ('COOKING', 'Cooking'),
        ('HEALTH', 'Health'),
        ('OTHER', 'Other'),
    ]
    
    title = models.CharField(max_length=200)
    content = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    file = models.FileField(upload_to='educational_content/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.title


class Feedback(models.Model):
    FEEDBACK_TYPES = [
        ('INACCURATE_DATA', 'Inaccurate Data'),
        ('MISSING_VENDOR', 'Missing Vendor'),
        ('APP_ISSUE', 'App Issue'),
        ('SUGGESTION', 'Suggestion'),
        ('OTHER', 'Other'),
    ]
    
    STATUS_CHOICES = [
        ('NEW', 'New'),
        ('IN_PROGRESS', 'In Progress'),
        ('RESOLVED', 'Resolved'),
        ('CLOSED', 'Closed'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    feedback_type = models.CharField(max_length=20, choices=FEEDBACK_TYPES)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='NEW')
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    admin_notes = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.get_feedback_type_display()} - {self.created_at}"

