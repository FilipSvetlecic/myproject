from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from datetime import timedelta


class Control(models.Model):
    CONTROL_TYPES = [
        ('CLAUSE', 'Clause'),
        ('ORGANIZATIONAL', 'Organizational'),
        ('PEOPLE', 'People'),
        ('PHYSICAL', 'Physical'),
        ('TECHNOLOGICAL', 'Technological'),
    ]
    
    control_id = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=300)
    description = models.TextField()
    control_type = models.CharField(max_length=20, choices=CONTROL_TYPES)
    guidance = models.TextField(blank=True, help_text="What good evidence looks like")
    freshness_days = models.IntegerField(default=365, help_text="How often evidence should be refreshed (days)")
    
    class Meta:
        ordering = ['control_id']
    
    def __str__(self):
        return f"{self.control_id} - {self.title}"
    
    def get_status(self):
        """Returns GREEN, AMBER, or RED based on evidence freshness"""
        latest_evidence = self.evidence_set.order_by('-upload_date').first()
        
        if not latest_evidence:
            return 'RED'
        
        days_old = (timezone.now().date() - latest_evidence.upload_date).days
        threshold = self.freshness_days
        
        if days_old <= threshold * 0.75:
            return 'GREEN'
        elif days_old <= threshold:
            return 'AMBER'
        else:
            return 'RED'
    
    def get_latest_evidence_date(self):
        latest = self.evidence_set.order_by('-upload_date').first()
        return latest.upload_date if latest else None


class Evidence(models.Model):
    EVIDENCE_TYPES = [
        ('DOCUMENT', 'Document (PDF, Policy, Report)'),
        ('SCREENSHOT', 'Screenshot/Photo'),
        ('CONFIG', 'Configuration Snippet'),
        ('LINK', 'URL/Link'),
        ('ATTESTATION', 'Attestation Note'),
    ]
    
    control = models.ForeignKey(Control, on_delete=models.CASCADE)
    evidence_type = models.CharField(max_length=20, choices=EVIDENCE_TYPES)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    
    # For different types of evidence
    file = models.FileField(upload_to='evidence/', blank=True, null=True)
    link = models.URLField(blank=True)
    text_content = models.TextField(blank=True)
    
    upload_date = models.DateField(default=timezone.now)
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    
    class Meta:
        ordering = ['-upload_date']
        verbose_name_plural = 'Evidence'
    
    def __str__(self):
        return f"{self.control.control_id} - {self.title}"


class AuditPackage(models.Model):
    name = models.CharField(max_length=200)
    created_date = models.DateTimeField(auto_now_add=True)
    controls = models.ManyToManyField(Control)
    notes = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.name} ({self.created_date.strftime('%Y-%m-%d')})"