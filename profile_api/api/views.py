from django.shortcuts import render

# Create your views here.
import requests
from datetime import datetime, timezone
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

@api_view(['GET'])
def me(request):
    try:
        
        cat_response = requests.get('https://catfact.ninja/fact', timeout=5)
        if cat_response.status_code == 200:
            cat_fact = cat_response.json().get('fact', 'No cat fact available.')
        else:
            cat_fact = "couldn't fetch a cat fact at this time."
    except requests.RequestException:
        cat_fact = "Error fetching cat fact. Please try again later."
        
    data = {
        "status": "success",
        "user": {
            "email": "hibeenovul19@gmail.com",
            "name": "Ibrahim Adeyemi Ogunleke",
            "stack": "Python/Django"
        },
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "fact": cat_fact
    }
    return Response(data, content_type="application/json", status=status.HTTP_200_OK)