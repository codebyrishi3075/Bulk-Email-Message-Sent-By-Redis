from celery import shared_task
from django.core.mail import send_mail
from .models import UploadCSV
from django.conf import settings

@shared_task
def sent_bulk_email(message):
    user = UploadCSV.objects.all()

    emails = UploadCSV.objects.values_list('email', flat=True)

    for email in emails:
        send_mail(
            subject='Welcome Message',
            message=message,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email],
            fail_silently=False,
        )
    return f'Email Sent Successfully to {len(emails)} Users.'