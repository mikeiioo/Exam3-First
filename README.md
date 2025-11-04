# Eat-EBT

Django web application for food assistance eligibility and benefits management.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set environment variables (optional):
```bash
export GOOGLE_MAPS_API_KEY=your_key_here
export OPENAI_API_KEY=your_key_here
```

3. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. Create superuser:
```bash
python manage.py createsuperuser
```

5. Run server:
```bash
python manage.py runserver
```

## Features

- User authentication (Admin and Registered Users)
- Eligibility Quiz for SNAP, WIC, EBT Cash
- Benefit management and tracking
- Store locator with Google Maps
- Admin dashboard with metrics

