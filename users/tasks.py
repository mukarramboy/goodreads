from goodreads.celery import app
from django.core.mail import send_mail

@app.task(bind=True)
def send_email(subject, message, from_email, recipient_list):
     send_mail(
            subject,
            message,
            from_email,
            recipient_list,
        )