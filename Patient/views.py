from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse, JsonResponse

def patient(request):
    return HttpResponse("<h1>Hospital Management System</h1><h2>Welcome to Patient Module</h2>")

def patient_details(request):
    return HttpResponse("""
Patient Details<br><br>
Patient ID : P201<br>
Patient Name : Rahul Sharma<br>
Age : 28<br>
Gender : Male
""")

def patient_report(request):
    return HttpResponse("""
Medical Report<br><br>
Disease : Viral Fever<br>
Doctor : Dr. Ramesh Kumar<br>
Room : 203<br>
Status : Recovering
""")

def patient_bill(request):
    return HttpResponse("""
Patient Bill<br><br>
Consultation : ₹500<br>
Medicine : ₹850<br>
Lab Test : ₹1500<br>
Total : ₹2850
""")

def patient_id(request, id):
    return HttpResponse(f"Patient ID : {id}")

def patient_name(request, name):
    return HttpResponse(f"Patient Name : {name}")

def patient_api(request):
    return JsonResponse({
        "message":"Welcome to Patient API"
    })

def patient_api_details(request):
    return JsonResponse({
        "patient_id":"P201",
        "patient_name":"Rahul Sharma",
        "age":28,
        "gender":"Male",
        "disease":"Viral Fever"
    })

def add_patient(request):
    return JsonResponse({
        "message":"Patient Added Successfully"
    })

def update_patient(request):
    return JsonResponse({
        "message":"Patient Updated Successfully"
    })

def delete_patient(request):
    return JsonResponse({
        "message":"Patient Deleted Successfully"
    })