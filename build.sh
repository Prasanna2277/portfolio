#!/usr/bin/env bash
# Build script for Render deployment

set -o errexit

pip install -r requirements.txt

# Collect static files
python manage.py collectstatic --no-input

# Run migrations
python manage.py migrate

# Seed database if empty (only runs if Profile doesn't exist)
python manage.py shell -c "
from core.models import Profile
if not Profile.objects.exists():
    from django.core.management import call_command
    call_command('seed_data')
    print('Database seeded.')
else:
    print('Database already has data, skipping seed.')
"
