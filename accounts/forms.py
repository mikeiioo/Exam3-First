from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import EligibilityQuiz, User


class UserRegistrationForm(UserCreationForm):
    is_admin = forms.BooleanField(required=False, label='Register as Admin')
    zip_code = forms.CharField(max_length=10, required=False)
    county = forms.CharField(max_length=100, required=False)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'is_admin', 'zip_code', 'county')


class EligibilityQuizForm(forms.ModelForm):
    class Meta:
        model = EligibilityQuiz
        fields = ['age', 'household_size', 'monthly_income', 'has_children', 
                  'is_pregnant', 'is_disabled']
        widgets = {
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'household_size': forms.NumberInput(attrs={'class': 'form-control'}),
            'monthly_income': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'has_children': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_pregnant': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_disabled': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

