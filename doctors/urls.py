from django.urls import path
from patients.views import patient_delete
from .views import DoctorListCreateApiView, doctor_create, doctor_delete, doctors_list,doctor_edit
urlpatterns =[
    path('',doctors_list),
    path('<int:pk>/edit', doctor_edit),
    path('create/', doctor_create),
    path('<int:pk>/delete', doctor_delete),
    path('api', DoctorListCreateApiView.as_view())
]