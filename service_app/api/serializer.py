from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.conf import settings
from dotenv import load_dotenv

load_dotenv()
User = get_user_model()
