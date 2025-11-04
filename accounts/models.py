from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    is_admin = models.BooleanField(default=False)
    zip_code = models.CharField(max_length=10, blank=True)
    county = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return self.username


class EligibilityQuiz(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    age = models.IntegerField()
    household_size = models.IntegerField()
    monthly_income = models.DecimalField(max_digits=10, decimal_places=2)
    has_children = models.BooleanField(default=False)
    is_pregnant = models.BooleanField(default=False)
    is_disabled = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    snap_eligible = models.BooleanField(default=False)
    wic_eligible = models.BooleanField(default=False)
    ebt_cash_eligible = models.BooleanField(default=False)


class Document(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    document_type = models.CharField(max_length=50)
    file = models.FileField(upload_to='documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    verified = models.BooleanField(default=False)

