from django.dispatch import receiver
from auth_app.models import Profiles
from django.db.models.signals import post_save
from django.conf import settings
import django_rq

from auth_app.email_factory import EmailFactory

from dotenv import load_dotenv
load_dotenv()


'''
After creating a new account, it will send an email to the user with a link to activate their account.
'''
@receiver(post_save, sender=Profiles)
def send_verification_email(sender, instance, created, **kwargs):

    if settings.USE_DEV_ENVIRONMENT:
        sendMail(created, instance)
    else:
        queue = django_rq.get_queue('default', autocommit=True)
        queue.enqueue(sendMail,created, instance)


def sendMail(created, instance):
    if created:
        email_factory = EmailFactory()
        email_factory.send_verification_email(instance)
