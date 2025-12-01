from django.shortcuts import render, redirect
from django.http import HttpResponse

from django.contrib import messages

from .models import Departments, Doctors, ContactUs
from. forms import BookingForm, ContactUsForm

# Create your views here.

def index(request):
    
    numbers = {
        'fruits': ['banana', 'apple','grapes']
        
    }
    return render(request, 'index.html', numbers)

def about(request):
    doctors = Doctors.objects.all()
    return render(request, 'about.html', {'doctors': doctors})

def booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'confirmation.html')
    form = BookingForm()
    dict_form={
        'form': form
    }
    return render(request, 'booking.html', dict_form)

def doctors(request):
    dict_docs = {
        'doctors' : Doctors.objects.all()
    }
    return render(request, 'doctors.html', dict_docs)

def contact(request):
    if request.method == 'POST':
        form = ContactUsForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for contacting us! We will get back to you soon.')
            return redirect('contact')  # replace 'contact' with your actual URL name
    else:
        form = ContactUsForm()

    return render(request, 'contact.html', {'form': form})

def department(request):
    dict_dept={
        'dept': Departments.objects.all()
    }
    return render(request, 'department.html', dict_dept)