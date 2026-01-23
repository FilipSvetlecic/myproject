from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, FileResponse
from django.db.models import Q, Count
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from .models import Control, Evidence, AuditPackage
from .forms import EvidenceForm
import json
import zipfile
import io
from datetime import datetime


class CustomLoginView(LoginView):
    """Custom login view"""
    template_name = 'iso27001/login.html'
    redirect_authenticated_user = True
    redirect_url = 'dashboard'


class CustomLogoutView(LogoutView):
    """Custom logout view - allows both GET and POST"""
    next_page = 'login'
    
    def get(self, request, *args, **kwargs):
        """Handle GET requests by logging out and redirecting"""
        logout(request)
        return redirect('login')


@login_required(login_url='login')
def dashboard(request):
    """Main dashboard showing coverage and status"""
    controls = Control.objects.all()
    
    total_controls = controls.count()
    controls_with_evidence = controls.annotate(
        evidence_count=Count('evidence')
    ).filter(evidence_count__gt=0).count()
    
    # Status breakdown
    green = sum(1 for c in controls if c.get_status() == 'GREEN')
    amber = sum(1 for c in controls if c.get_status() == 'AMBER')
    red = sum(1 for c in controls if c.get_status() == 'RED')
    
    coverage_percent = (controls_with_evidence / total_controls * 100) if total_controls > 0 else 0
    
    context = {
        'total_controls': total_controls,
        'controls_with_evidence': controls_with_evidence,
        'coverage_percent': round(coverage_percent, 1),
        'green_count': green,
        'amber_count': amber,
        'red_count': red,
        'recent_evidence': Evidence.objects.order_by('-upload_date')[:10]
    }
    
    return render(request, 'iso27001/dashboard.html', context)


@login_required(login_url='login')
def control_catalog(request):
    """Browse all controls with search/filter"""
    controls = Control.objects.all()
    
    # Search
    search = request.GET.get('search', '')
    if search:
        controls = controls.filter(
            Q(control_id__icontains=search) |
            Q(title__icontains=search) |
            Q(description__icontains=search)
        )
    
    # Filter by type
    control_type = request.GET.get('type', '')
    if control_type:
        controls = controls.filter(control_type=control_type)
    
    # Filter by status
    status_filter = request.GET.get('status', '')
    if status_filter:
        filtered_controls = [c for c in controls if c.get_status() == status_filter]
        controls = filtered_controls
    
    context = {
        'controls': controls,
        'search': search,
        'control_type': control_type,
        'status_filter': status_filter,
        'control_types': Control.CONTROL_TYPES,
    }
    
    return render(request, 'iso27001/catalog.html', context)


@login_required(login_url='login')
def control_detail(request, control_id):
    """View single control with all evidence"""
    control = get_object_or_404(Control, id=control_id)
    evidence_list = control.evidence_set.all()
    
    context = {
        'control': control,
        'evidence_list': evidence_list,
        'status': control.get_status(),
        'latest_date': control.get_latest_evidence_date(),
    }
    
    return render(request, 'iso27001/control_detail.html', context)


@login_required(login_url='login')
def add_evidence(request, control_id):
    """Add evidence to a control"""
    control = get_object_or_404(Control, id=control_id)
    
    if request.method == 'POST':
        form = EvidenceForm(request.POST, request.FILES)
        if form.is_valid():
            evidence = form.save(commit=False)
            evidence.control = control
            evidence.uploaded_by = request.user
            evidence.save()
            return redirect('control_detail', control_id=control.id)
    else:
        form = EvidenceForm()
    
    context = {
        'form': form,
        'control': control,
    }
    
    return render(request, 'iso27001/add_evidence.html', context)


@login_required(login_url='login')
def export_package(request):
    """Export selected controls as audit package"""
    if request.method == 'POST':
        selected_ids = request.POST.getlist('controls')
        controls = Control.objects.filter(id__in=selected_ids)
        
        # Create ZIP file in memory
        zip_buffer = io.BytesIO()
        
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            # Create manifest
            manifest = []
            
            for control in controls:
                control_data = {
                    'control_id': control.control_id,
                    'title': control.title,
                    'description': control.description,
                    'status': control.get_status(),
                    'evidence': []
                }
                
                # Add evidence files
                for evidence in control.evidence_set.all():
                    evidence_info = {
                        'type': evidence.evidence_type,
                        'title': evidence.title,
                        'description': evidence.description,
                        'upload_date': evidence.upload_date.isoformat(),
                    }
                    
                    if evidence.file:
                        filename = f"{control.control_id}_{evidence.file.name}"
                        zip_file.writestr(filename, evidence.file.read())
                        evidence_info['file'] = filename
                    
                    if evidence.link:
                        evidence_info['link'] = evidence.link
                    
                    if evidence.text_content:
                        evidence_info['text_content'] = evidence.text_content
                    
                    control_data['evidence'].append(evidence_info)
                
                manifest.append(control_data)
            
            # Write manifest
            zip_file.writestr('manifest.json', json.dumps(manifest, indent=2))
            
            # Create HTML index
            html_content = generate_index_html(controls)
            zip_file.writestr('index.html', html_content)
        
        zip_buffer.seek(0)
        response = HttpResponse(zip_buffer.read(), content_type='application/zip')
        response['Content-Disposition'] = f'attachment; filename=iso27001_audit_package_{datetime.now().strftime("%Y%m%d")}.zip'
        
        return response
    
    # GET request - show selection form
    controls = Control.objects.all()
    context = {'controls': controls}
    return render(request, 'iso27001/export.html', context)


def generate_index_html(controls):
    """Generate HTML index for audit package"""
    html = """<!DOCTYPE html>
<html>
<head>
    <title>ISO 27001:2022 Audit Package</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        h1 { color: #333; }
        .control { border: 1px solid #ddd; padding: 15px; margin: 10px 0; }
        .status-GREEN { background-color: #d4edda; }
        .status-AMBER { background-color: #fff3cd; }
        .status-RED { background-color: #f8d7da; }
        .evidence { margin: 10px 0; padding: 10px; background: #f8f9fa; }
    </style>
</head>
<body>
    <h1>ISO 27001:2022 Audit Package</h1>
    <p>Generated: """ + datetime.now().strftime('%Y-%m-%d %H:%M:%S') + """</p>
"""
    
    for control in controls:
        status = control.get_status()
        html += f"""
    <div class="control status-{status}">
        <h2>{control.control_id} - {control.title}</h2>
        <p><strong>Status:</strong> {status}</p>
        <p>{control.description}</p>
        <h3>Evidence:</h3>
"""
        
        for evidence in control.evidence_set.all():
            html += f"""
        <div class="evidence">
            <strong>{evidence.title}</strong> ({evidence.evidence_type})<br>
            {evidence.description}<br>
            <small>Uploaded: {evidence.upload_date}</small>
        </div>
"""
        
        html += "    </div>\n"
    
    html += """
</body>
</html>"""
    
    return html