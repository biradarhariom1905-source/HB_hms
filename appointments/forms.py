from django import forms
from .models import Appointment

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['patient', 'doctor', 'appointment_time', 'appointment_status']
        widgets = {
            'appointment_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'appointment_status': forms.Select(choices=[
                ('Scheduled', 'Scheduled'),
                ('Completed', 'Completed'),
                ('Cancelled', 'Cancelled'),
            ]),
        }