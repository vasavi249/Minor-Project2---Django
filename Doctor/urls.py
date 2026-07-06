from django.urls import path
from . import views

urlpatterns = [
    path('', views.doctor),
    path('details/', views.doctor_details),
    path('profile/', views.doctor_profile),
    path('contact/', views.doctor_contact),

    path('<int:id>/', views.doctor_id),
    path('<str:name>/', views.doctor_name),

    path('api/', views.doctor_api),
    path('api/details/', views.doctor_api_details),
    path('api/add/', views.add_doctor),
    path('api/update/', views.update_doctor),
    path('api/delete/', views.delete_doctor),
]