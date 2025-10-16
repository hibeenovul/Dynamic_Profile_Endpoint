#!/bin/sh
echo "Starting Django on port $PORT"
python manage.py migrate
python manage.py collectstatic --noinput
exec gunicorn profile_api.wsgi:application --bind 0.0.0.0:$PORT --workers 2 --timeout 60
