from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.contrib.auth.tokens import default_token_generator

import os

class EmailFactory:
    
    def __init__(self):
        self.project_name = os.environ.get("PROJECT_NAME", 'noname')
        self.from_email = os.environ.get("DEFAULT_FROM_EMAIL", f"noreply@{self.project_name}.de")
        self.basis_url_frontend = os.environ.get("BASIS_URL_FRONTEND", "http://localhost:5500")
        self.basis_url_backend = os.environ.get("BASIS_URL_BACKEND", "http://localhost:8000")

        self.background_color = "#e6e6e6"
        self.text_color = "#282D37"
        self.button_color = "#2090eb"

        self.path_to_logo = f"{self.basis_url_backend}/media/logo/logo.png"

        self.context = {
            "logo_url": self.path_to_logo,
            "base_name": self.project_name,
            "background_color" : self.background_color,
            "text_color": self.text_color,
            "button_color": self.button_color
        }


    def send_verification_email(self, user):
        if not user.is_superuser and user.is_active:
            user.is_active = False
            user.save()
        
        uidb64_id = urlsafe_base64_encode(force_bytes(user.pk))
        
        context = self.context 
        context["username"] = user.username
        context["subject"] = f"Willkommen bei {self.project_name}"
        context["verify_link"] = f"{self.basis_url_frontend}/pages/auth/activate.html?uid={uidb64_id}&token={user.email_token}"

        html_content = render_to_string("emails/verification_email.html", context)
        email = EmailMultiAlternatives(context["subject"], "", self.from_email, [user.email])
        email.attach_alternative(html_content, "text/html")
        email.send()




    def send_reset_password_email(self, user):

        userId = urlsafe_base64_encode(force_bytes(user.pk))
        token  = default_token_generator.make_token(user)

        context = self.context 
        context["username"] = user.username
        context["subject"] = "Reset your Password"
        context["verify_link"] = f'{self.base_url_frontend}/pages/auth/confirm_password.html?uid={userId}&token={token}'

        html_content = render_to_string("emails/reset-password.html", context)
        email = EmailMultiAlternatives(subject=context["subject"], from_email=self.from_email, to=[user.email])
        email.attach_alternative(html_content, "text/html")
        email.send()

