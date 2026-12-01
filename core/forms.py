from django import forms
from .models import ContactSubmission

class ContactForm(forms.ModelForm):
    # Honeypot field invisible to humans, used to catch automated spam bots
    honeypot = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'd-none',
            'autocomplete': 'off',
            'tabindex': '-1',
            'aria-hidden': 'true',
        })
    )

    class Meta:
        model = ContactSubmission
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Subject'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Your Message', 'rows': 5}),
        }

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get('honeypot'):
            raise forms.ValidationError('Bot submission detected.')
        return cleaned_data
