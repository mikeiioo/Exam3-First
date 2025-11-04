import os
from django.conf import settings


def openai_assist(prompt):
    api_key = settings.OPENAI_API_KEY
    if api_key == 'YOUR_API_KEY_HERE':
        return None
    
    return None

