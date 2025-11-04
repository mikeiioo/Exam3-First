from django.db import models
from accounts.models import User


class Benefit(models.Model):
    BENEFIT_TYPES = [
        ('SNAP', 'SNAP'),
        ('WIC', 'WIC'),
        ('EBT_CASH', 'EBT Cash'),
    ]
    
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('ACTIVE', 'Active'),
        ('SUSPENDED', 'Suspended'),
        ('EXPIRED', 'Expired'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    benefit_type = models.CharField(max_length=20, choices=BENEFIT_TYPES)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    applied_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    zip_code = models.CharField(max_length=10, blank=True)
    county = models.CharField(max_length=100, blank=True)

