from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('report/', views.report_incident, name='report_incident'),
    path('incidents/', views.view_incidents, name='view_incidents'),
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),
    path('update-incident/<int:incident_id>/', views.update_incident, name='update_incident'),
]
