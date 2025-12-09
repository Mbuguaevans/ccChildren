from django.db import models


class Donation(models.Model):
    DONATION_TYPES = [
        ('money', 'Money Donation'),
        ('items', 'Food / Clothes / Items'),
        ('none', 'Prayer Support Only'),
    ]

    ITEM_TYPES = [
        ('', 'Choose...'),
        ('food', 'Food'),
        ('clothes', 'Clothes'),
        ('books', 'Books'),
        ('beddings', 'Beddings'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    donation_type = models.CharField(max_length=10, choices=DONATION_TYPES)

    # Money fields
    money_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    power_support = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    # Item fields
    item_type = models.CharField(max_length=20, choices=ITEM_TYPES, blank=True)
    item_description = models.TextField(blank=True)

    # General
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.get_donation_type_display()}"


class HelpRequest(models.Model):
    REQUEST_TYPES = [
        ('financial', 'Financial Assistance'),
        ('food', 'Food Support'),
        ('clothing', 'Clothing'),
        ('shelter', 'Shelter/Housing'),
        ('education', 'Educational Support'),
        ('medical', 'Medical Assistance'),
        ('counseling', 'Counseling/Spiritual'),
        ('other', 'Other'),
    ]

    URGENCY_LEVELS = [
        ('low', 'Low - Can wait 2+ weeks'),
        ('medium', 'Medium - Needs help within 2 weeks'),
        ('high', 'High - Urgent (within days)'),
        ('emergency', 'Emergency - Immediate need'),
    ]

    # Personal Information
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    age = models.IntegerField()
    family_members = models.IntegerField(verbose_name="Number of family members")

    # Request Details
    request_type = models.CharField(max_length=20, choices=REQUEST_TYPES)
    urgency = models.CharField(max_length=20, choices=URGENCY_LEVELS, default='medium')

    # Description
    description = models.TextField(verbose_name="Describe your situation in detail")
    specific_needs = models.TextField(verbose_name="Specific items or help needed")

    # Supporting Information
    income_source = models.CharField(max_length=200, blank=True, verbose_name="Current source of income")
    monthly_income = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    # Supporting Documents (optional)
    has_documents = models.BooleanField(default=False, verbose_name="Do you have supporting documents?")
    document_details = models.TextField(blank=True, verbose_name="List available documents")

    # Follow-up
    preferred_contact = models.CharField(max_length=20,
                                         choices=[('phone', 'Phone'), ('email', 'Email'), ('either', 'Either')],
                                         default='either')
    best_time = models.CharField(max_length=100, blank=True, verbose_name="Best time to contact")

    # Status tracking
    status = models.CharField(max_length=20,
                              choices=[('pending', 'Pending'), ('reviewing', 'Under Review'),
                                       ('approved', 'Approved'), ('declined', 'Declined'),
                                       ('completed', 'Completed')],
                              default='pending')
    notes = models.TextField(blank=True, verbose_name="Admin Notes")

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.full_name} - {self.get_request_type_display()} ({self.status})"