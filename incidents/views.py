from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Incident
from .forms import IncidentForm, IncidentUpdateForm

def home(request):
    return render(request, 'incidents/home.html')

def report_incident(request):
    if request.method == 'POST': #user submitted the form
        form = IncidentForm(request.POST)
        if form.is_valid():
            form.save() #create happens here of crud
            messages.success(request, 'Incident reported successfully!')
            return redirect('view_incidents')
    else:
        form = IncidentForm()
    return render(request, 'incidents/report_incident.html', {'form': form})

def view_incidents(request):
    incidents = Incident.objects.all() #fetch all incidents from the database and read all incidents from (CRUD)
    return render(request, 'incidents/view_incidents.html', {'incidents': incidents})

def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Invalid credentials or insufficient permissions')
    return render(request, 'incidents/admin_login.html')

@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        messages.error(request, 'Access denied')
        return redirect('home')
    incidents = Incident.objects.all()
    return render(request, 'incidents/admin_dashboard.html', {'incidents': incidents})

@login_required
def update_incident(request, incident_id):
    if not request.user.is_staff:
        messages.error(request, 'Access denied')
        return redirect('home')
    
    incident = get_object_or_404(Incident, id=incident_id)
    if request.method == 'POST':
        form = IncidentUpdateForm(request.POST, instance=incident)
        if form.is_valid():
            form.save()
            messages.success(request, 'Incident updated successfully!')
            return redirect('admin_dashboard')
    else:
        form = IncidentUpdateForm(instance=incident)
    return render(request, 'incidents/update_incident.html', {'form': form, 'incident': incident})

@login_required
def admin_logout(request):
    logout(request)
    messages.success(request, 'Logged out successfully')
    return redirect('home')
