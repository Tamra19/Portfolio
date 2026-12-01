import logging
from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm
from .models import SocialLink
from projects.models import Project

logger = logging.getLogger(__name__)

def home(request):
    social_links = SocialLink.objects.filter(is_active=True)
    featured_projects = Project.objects.filter(is_featured=True)[:3]
    return render(request, 'core/home.html', {
        'social_links': social_links,
        'featured_projects': featured_projects,
    })

def about(request):
    return render(request, 'core/about.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            submission = form.save()
            
            # Send email notification if recipient is configured
            recipient = getattr(settings, 'CONTACT_EMAIL', '') or getattr(settings, 'EMAIL_HOST_USER', '')
            if recipient:
                subject = f"[Portfolio Contact] {submission.subject}"
                body = (
                    f"You received a new inquiry via your portfolio contact form:\n\n"
                    f"Name: {submission.name}\n"
                    f"Email: {submission.email}\n"
                    f"Subject: {submission.subject}\n\n"
                    f"Message:\n{submission.message}\n"
                )
                from_email = getattr(settings, 'DEFAULT_FROM_EMAIL', '') or recipient
                try:
                    send_mail(
                        subject,
                        body,
                        from_email,
                        [recipient],
                        fail_silently=False,
                    )
                except Exception as e:
                    logger.error(f"Failed to dispatch contact notification email: {e}")
            
            messages.success(request, 'Your message has been sent successfully. I will get back to you soon!')
            return redirect('contact')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ContactForm()
    
    return render(request, 'core/contact.html', {'form': form})
