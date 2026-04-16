from django.urls import path
from .views import appointment_delete, appointment_list, appointment_edit, appointment_create

urlpatterns = [
    path('', appointment_list, name='appointment_list'),  # ← added name here
    path('create/', appointment_create, name='appointment_create'),
    path('<int:pk>/edit/', appointment_edit, name='appointment_edit'),
    path('<int:pk>/delete/', appointment_delete, name='appointment_delete'),
]