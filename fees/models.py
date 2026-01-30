from django.db import models
from django.contrib.auth.models import User

# 1. MOVE FEESTRUCTURE TO THE TOP
class FeeStructure(models.Model):
    grade = models.CharField(max_length=10, unique=True)
    total_amount_due = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.grade} - {self.total_amount_due} KES"

# 2. PARENT CAN STAY HERE
class Parent(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name

# 3. STUDENT NOW KNOWS WHAT FEESTRUCTURE IS
class Student(models.Model):
    name = models.CharField(max_length=100)
    admission_number = models.CharField(max_length=20, unique=True)
    # Reference to the model defined above
    grade_level = models.ForeignKey(FeeStructure, on_delete=models.SET_NULL, null=True)
    parent = models.ForeignKey(Parent, on_delete=models.CASCADE, related_name='children')

    @property
    def total_paid(self):
        return sum(payment.amount for payment in self.payments.all())

    @property
    def balance_remaining(self):
        if self.grade_level:
            return self.grade_level.total_amount_due - self.total_paid
        return 0

    def __str__(self):
        return f"{self.name} ({self.admission_number})"

# 4. PAYMENT AT THE BOTTOM
class Payment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date_paid = models.DateField(auto_now_add=True)
    reference_code = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return f"{self.student.name} - {self.amount} - {self.reference_code}"
    

from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail

@receiver(post_save, sender=Payment)
def send_payment_notification(sender, instance, created, **kwargs):
    if created:  # Only send if a NEW payment was created
        student = instance.student
        parent = student.parent
        
        if parent.email:
            subject = f"Payment Received: {student.name}"
            message = (
                f"Dear {parent.name},\n\n"
                f"We have received a payment of KES {instance.amount} for {student.name}.\n"
                f"Reference: {instance.reference_code}\n"
                f"New Balance: KES {student.balance_remaining}\n\n"
                f"Thank you for your payment."
            )
            
            send_mail(
                subject,
                message,
                'notifications@schoolfees.com',
                [parent.email],
                fail_silently=False,
            )