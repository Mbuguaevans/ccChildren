from django.contrib import admin
from .models import Donation, HelpRequest


class DonationAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'phone',
        'donation_type_formatted',
        'money_amount_display',
        'created_at_formatted'
    ]

    list_filter = ['donation_type', 'created_at']
    search_fields = ['name', 'phone', 'message']

    def donation_type_formatted(self, obj):
        return obj.get_donation_type_display()

    donation_type_formatted.short_description = 'Type'
    donation_type_formatted.admin_order_field = 'donation_type'

    def money_amount_display(self, obj):
        if obj.money_amount:
            return f"${obj.money_amount}"
        return "-"

    money_amount_display.short_description = 'Amount'

    def created_at_formatted(self, obj):
        return obj.created_at.strftime("%Y-%m-%d %H:%M")

    created_at_formatted.short_description = 'Date Submitted'
    created_at_formatted.admin_order_field = 'created_at'


admin.site.register(Donation, DonationAdmin)


@admin.register(HelpRequest)
class HelpRequestAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'request_type', 'urgency', 'status', 'created_at']
    list_filter = ['status', 'urgency', 'request_type', 'created_at']
    search_fields = ['full_name', 'email', 'phone', 'description']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['status']

    fieldsets = (
        ('Personal Information', {
            'fields': ('full_name', 'email', 'phone', 'address', 'age', 'family_members')
        }),
        ('Request Details', {
            'fields': ('request_type', 'urgency', 'description', 'specific_needs')
        }),
        ('Financial Information', {
            'fields': ('income_source', 'monthly_income', 'has_documents', 'document_details')
        }),
        ('Follow-up Information', {
            'fields': ('preferred_contact', 'best_time')
        }),
        ('Administrative', {
            'fields': ('status', 'notes', 'created_at', 'updated_at')
        }),
    )