from django.db import models

class Incident(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('under_review', 'Under Review'),
        ('resolved', 'Resolved'),
    ]
    
    INCIDENT_TYPE_CHOICES = [
        ('harassment', 'Harassment'),
        ('stalking', 'Stalking'),
        ('inappropriate_behavior', 'Inappropriate Behavior'),
        ('safety_concern', 'Safety Concern'),
        ('other', 'Other'),
    ]
    
    GENDER_CHOICES = [
        ('female', 'Female'),
        ('male', 'Male'),
        ('other', 'Other'),
        ('prefer_not_to_say', 'Prefer not to say'),
    ]
    
    name = models.CharField(max_length=200)
    gender = models.CharField(max_length=20, choices=GENDER_CHOICES)
    student_id = models.CharField(max_length=50)
    incident_type = models.CharField(max_length=50, choices=INCIDENT_TYPE_CHOICES)
    location = models.CharField(max_length=200)
    date_time = models.DateTimeField()
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    action_taken = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']  #show most recent incidents first
    
    def __str__(self):
        return f"{self.get_incident_type_display()} at {self.location} - {self.status}" 
