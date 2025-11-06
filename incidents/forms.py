from django import forms
from .models import Incident

class IncidentForm(forms.ModelForm):
    class Meta:
        model = Incident
        fields = ['name', 'gender', 'student_id', 'incident_type', 'location', 'date_time', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your full name'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'student_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your student ID number'}),
            'incident_type': forms.Select(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Library Building, 2nd Floor'}),
            'date_time': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Please provide details about the incident...'}),
        }

class IncidentUpdateForm(forms.ModelForm):
    class Meta:
        model = Incident
        fields = ['status', 'action_taken']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'}),
            'action_taken': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Describe the action taken...'}),
        }
