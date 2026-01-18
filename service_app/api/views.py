from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView 
from django.contrib.auth import get_user_model
from dotenv import load_dotenv
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()
load_dotenv()

User = get_user_model()
