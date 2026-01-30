from django.contrib import admin
from .models import Parent, Student, Payment, FeeStructure

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    # These are the columns that will show up in the list
    list_display = ('name', 'admission_number', 'grade_level', 'get_total_paid', 'get_balance')
    search_fields = ('name', 'admission_number')

    # This pulls the 'total_paid' property from your models.py
    def get_total_paid(self, obj):
        return f"{obj.total_paid} KES"
    get_total_paid.short_description = 'Total Paid'

    # This pulls the 'balance_remaining' property from your models.py
    def get_balance(self, obj):
        return f"{obj.balance_remaining} KES"
    get_balance.short_description = 'Current Balance'

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('student', 'amount', 'reference_code', 'date_paid')
    search_fields = ('reference_code', 'student__name')

# We can keep these simple
admin.site.register(Parent)
admin.site.register(FeeStructure)