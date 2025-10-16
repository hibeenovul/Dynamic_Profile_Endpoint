# Use official Python image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy requirements first for caching
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the project
COPY . .

# Make a start script
RUN echo '#!/bin/sh\n\
echo "Running migrations..."\n\
python manage.py migrate\n\
echo "Collecting static files..."\n\
python manage.py collectstatic --noinput\n\
echo "Starting Gunicorn..."\n\
exec gunicorn profile_api.wsgi:application --bind 0.0.0.0:$PORT --workers 2 --timeout 60' \
> start.sh

# Make it executable
RUN chmod +x start.sh

# Expose port (optional for Railway)
EXPOSE 8000

# Use the shell script to start the app
CMD ["./start.sh"]
