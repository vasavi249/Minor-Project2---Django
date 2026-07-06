from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse, JsonResponse

def doctor(request):
    return HttpResponse("<h1>Hospital Management System</h1><h2>Welcome to Doctor Module</h2>")

def doctor_details(request):
    return HttpResponse("""
Doctor Details<br><br>
Doctor ID : D101<br>
Doctor Name : Dr. Ramesh Kumar<br>
Specialization : Cardiologist<br>
Experience : 12 Years<br>
Hospital : City Hospital
""")

def doctor_profile(request):
    return HttpResponse("""
Doctor Profile<br><br>
Qualification : MBBS, MD<br>
Department : Cardiology<br>
Available : Monday - Saturday<br>
Timing : 9 AM - 5 PM
""")

def doctor_contact(request):
    return HttpResponse("""
Doctor Contact<br><br>
Email : ramesh@hospital.com<br>
Phone : 9876543210
""")

def doctor_id(request, id):
    return HttpResponse(f"Doctor ID : {id}")

def doctor_name(request, name):
    return HttpResponse(f"Doctor Name : {name}")

def doctor_api(request):
    return JsonResponse({
        "message":"Welcome to Doctor API"
    })

def doctor_api_details(request):
    return JsonResponse({
        "doctor_id":"D101",
        "doctor_name":"Dr. Ramesh Kumar",
        "specialization":"Cardiologist",
        "experience":"12 Years",
        "hospital":"City Hospital"
    })

def add_doctor(request):
    return JsonResponse({
        "message":"Doctor Added Successfully"
    })

def update_doctor(request):
    return JsonResponse({
        "message":"Doctor Updated Successfully"
    })

def delete_doctor(request):
    return JsonResponse({
        "message":"Doctor Deleted Successfully"
    })