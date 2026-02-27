from django.shortcuts import render, get_object_or_404
from .models import Student
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

@login_required # This forces the user to log in first
def parent_dashboard(request, admission_number):
    student = get_object_or_404(Student, admission_number=admission_number)
    
    # SECURITY CHECK: Is this student linked to the logged-in parent?
    if student.parent.user != request.user:
        raise PermissionDenied # Prevents viewing other people's kids
    
    context = {
        'student': student,
        'payments': student.payments.all().order_by('-date_paid'),
    }
    return render(request, 'fees/dashboard.html', context)


def home(request):
    if request.method == "POST":
        adm_no = request.POST.get('admission_number')
        # This redirects the parent to their specific dashboard
        from django.shortcuts import redirect
        return redirect('parent_dashboard', admission_number=adm_no)
    
    return render(request, 'fees/home.html')


def print_statement(request, admission_number):
    student = get_object_or_404(Student, admission_number=admission_number)
    context = {
        'student': student,
        'payments': student.payments.all().order_by('-date_paid'),
    }
    return render(request, 'fees/statement_print.html', context)
from django.http import JsonResponse
from django.shortcuts import render

def chatbot(request):
    if request.method == "POST":
        message = request.POST.get("message", "").lower()

        if "balance" in message:
            response = "Please log in to check your balance."
        elif "fee" in message:
            response = "Form 1: 50,000 | Form 2: 52,000 | Form 3: 54,000 | Form 4: 56,000."
        elif "pay" in message:
            response = "Payments can be made via school account or mobile money."
        elif "hello" in message:
            response = "Hello! I am your AI Fee Assistant."
        else:
            response = "Sorry, I didn't understand that."

        return JsonResponse({"response": response})

    return JsonResponse({"response": "Invalid request"})
from django.shortcuts import render

def choose_login(request):
    return render(request, "fees/choose_login.html")