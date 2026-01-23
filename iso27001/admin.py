from django.contrib import admin
from .models import Control, Evidence, AuditPackage


@admin.register(Control)
class ControlAdmin(admin.ModelAdmin):
    list_display = ['control_id', 'title', 'control_type', 'freshness_days', 'get_status']
    list_filter = ['control_type']
    search_fields = ['control_id', 'title', 'description']
    ordering = ['control_id']


@admin.register(Evidence)
class EvidenceAdmin(admin.ModelAdmin):
    list_display = ['control', 'title', 'evidence_type', 'upload_date', 'uploaded_by']
    list_filter = ['evidence_type', 'upload_date']
    search_fields = ['title', 'description', 'control__control_id']
    date_hierarchy = 'upload_date'


@admin.register(AuditPackage)
class AuditPackageAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_date']
    filter_horizontal = ['controls']