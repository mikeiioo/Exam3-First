from django.contrib import admin
from .models import User, EligibilityQuiz, Document

admin.site.register(User)
admin.site.register(EligibilityQuiz)
admin.site.register(Document)

