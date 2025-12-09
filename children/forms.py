from django import forms
from .models import Donation, HelpRequest


class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'required': True}),
            'phone': forms.TextInput(attrs={'required': True}),
            'donation_type': forms.Select(attrs={'onchange': 'showOptionalFields()', 'required': True}),
            'money_amount': forms.NumberInput(attrs={'min': '0'}),
            'power_support': forms.NumberInput(attrs={'min': '0'}),
            'item_description': forms.Textarea(attrs={'rows': 3}),
            'message': forms.Textarea(attrs={'rows': 3}),
        }
class HelpRequestForm(forms.ModelForm):
    class Meta:
        model = HelpRequest
        fields = '__all__'
        exclude = ['status', 'notes']  # These are for admin only
        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'Enter your full name',
                'class': 'form-control'
            }),
            'description': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Please describe your current situation and why you need help...',
                'class': 'form-control'
            }),
            'specific_needs': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Be specific about what you need (e.g., $500 for rent, food for 2 weeks, school supplies for 3 children)',
                'class': 'form-control'
            }),
            'address': forms.Textarea(attrs={
                'rows': 2,
                'placeholder': 'Full address including city and postal code',
                'class': 'form-control'
            }),
            'age': forms.NumberInput(attrs={
                'min': 1,
                'max': 120,
                'class': 'form-control'
            }),
            'family_members': forms.NumberInput(attrs={
                'min': 1,
                'class': 'form-control'
            }),
            'monthly_income': forms.NumberInput(attrs={
                'min': 0,
                'step': '0.01',
                'class': 'form-control'
            }),
            'document_details': forms.Textarea(attrs={
                'rows': 2,
                'placeholder': 'E.g., ID copies, proof of income, medical reports, etc.',
                'class': 'form-control'
            }),
            'best_time': forms.TextInput(attrs={
                'placeholder': 'E.g., Weekdays 9am-5pm, Evenings after 6pm',
                'class': 'form-control'
            }),
        }
class HelpRequestForm(forms.ModelForm):
    class Meta:
        model = HelpRequest
        fields = '__all__'
        exclude = ['status', 'notes']  # These are for admin only
        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'Enter your full name',
                'class': 'form-control'
            }),
            'description': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Please describe your current situation and why you need help...',
                'class': 'form-control'
            }),
            'specific_needs': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Be specific about what you need (e.g., $500 for rent, food for 2 weeks, school supplies for 3 children)',
                'class': 'form-control'
            }),
            'address': forms.Textarea(attrs={
                'rows': 2,
                'placeholder': 'Full address including city and postal code',
                'class': 'form-control'
            }),
            'age': forms.NumberInput(attrs={
                'min': 1,
                'max': 120,
                'class': 'form-control'
            }),
            'family_members': forms.NumberInput(attrs={
                'min': 1,
                'class': 'form-control'
            }),
            'monthly_income': forms.NumberInput(attrs={
                'min': 0,
                'step': '0.01',
                'class': 'form-control'
            }),
            'document_details': forms.Textarea(attrs={
                'rows': 2,
                'placeholder': 'E.g., ID copies, proof of income, medical reports, etc.',
                'class': 'form-control'
            }),
            'best_time': forms.TextInput(attrs={
                'placeholder': 'E.g., Weekdays 9am-5pm, Evenings after 6pm',
                'class': 'form-control'
            }),
        }