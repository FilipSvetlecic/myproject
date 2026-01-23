from django.core.management.base import BaseCommand
from django.utils import timezone
from django.contrib.auth.models import User
from django.core.files.base import ContentFile
from datetime import timedelta
from pathlib import Path
from iso27001.models import Control, Evidence


class Command(BaseCommand):
    help = 'Load demo ISO 27001:2022 controls and evidence'

    def handle(self, *args, **kwargs):
        self.stdout.write('Loading ISO 27001:2022 demo data...')
        
        # Create or get the default test user
        user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'is_staff': True,
                'is_superuser': True,
            }
        )
        if created:
            user.set_password('admin123')
            user.save()
            self.stdout.write(self.style.SUCCESS('Created test user: admin / admin123'))
        else:
            self.stdout.write('Using existing admin user')
        
        # Clear existing data
        Control.objects.all().delete()
        Evidence.objects.all().delete()
        
        # Create sample controls with practical guidance
        controls_data = [
            # Clauses 4-10
            {
                'control_id': '4.1',
                'title': 'Understanding the organization and its context',
                'description': 'The organization shall determine external and internal issues relevant to its purpose and that affect its ability to achieve intended outcomes of its ISMS.',
                'control_type': 'CLAUSE',
                'guidance': 'Provide meeting minutes, SWOT analysis, risk register excerpts showing internal/external factors considered.',
                'freshness_days': 365,
            },
            {
                'control_id': '5.1',
                'title': 'Policies for information security',
                'description': 'Information security policy and topic-specific policies shall be defined, approved by management, published, communicated to and acknowledged by relevant personnel and relevant interested parties.',
                'control_type': 'CLAUSE',
                'guidance': 'Upload signed information security policy, evidence of distribution (email screenshots), acknowledgment records.',
                'freshness_days': 365,
            },
            {
                'control_id': '6.1',
                'title': 'Actions to address risks and opportunities',
                'description': 'The organization shall plan actions to address risks and opportunities to ensure the ISMS achieves intended outcomes.',
                'control_type': 'CLAUSE',
                'guidance': 'Risk assessment document, risk treatment plan, evidence of management review and approval.',
                'freshness_days': 180,
            },
            
            # Annex A Controls - Organizational
            {
                'control_id': 'A.5.1',
                'title': 'Policies for information security',
                'description': 'Information security policy and topic-specific policies shall be defined, approved, published, communicated and acknowledged.',
                'control_type': 'ORGANIZATIONAL',
                'guidance': 'Signed and dated policy documents, version control records, communication evidence (emails, training records).',
                'freshness_days': 365,
            },
            {
                'control_id': 'A.5.7',
                'title': 'Threat intelligence',
                'description': 'Information relating to information security threats shall be collected and analysed to produce threat intelligence.',
                'control_type': 'ORGANIZATIONAL',
                'guidance': 'Threat intelligence reports, vulnerability scan results, security bulletins subscribed to, incident trend analysis.',
                'freshness_days': 90,
            },
            
            # People Controls
            {
                'control_id': 'A.6.1',
                'title': 'Screening',
                'description': 'Background verification checks on all candidates for employment shall be carried out prior to joining the organization.',
                'control_type': 'PEOPLE',
                'guidance': 'Background check policy, sample redacted background check reports, HR records showing verification completion.',
                'freshness_days': 365,
            },
            {
                'control_id': 'A.6.2',
                'title': 'Terms and conditions of employment',
                'description': 'Employment contracts shall state the employee\'s and the organization\'s responsibilities for information security.',
                'control_type': 'PEOPLE',
                'guidance': 'Sample employment contracts with security clauses, NDA templates, acceptable use policy acknowledgments.',
                'freshness_days': 365,
            },
            {
                'control_id': 'A.6.3',
                'title': 'Information security awareness, education and training',
                'description': 'Personnel shall receive appropriate awareness, education and training relevant to their job function.',
                'control_type': 'PEOPLE',
                'guidance': 'Training schedule, attendance records, training materials, completion certificates, quiz results.',
                'freshness_days': 365,
            },
            
            # Physical Controls
            {
                'control_id': 'A.7.2',
                'title': 'Physical entry',
                'description': 'Secure areas shall be protected by appropriate entry controls and access points.',
                'control_type': 'PHYSICAL',
                'guidance': 'Access control system screenshots, badge reader logs, visitor sign-in logs, photos of entry points.',
                'freshness_days': 180,
            },
            {
                'control_id': 'A.7.4',
                'title': 'Physical security monitoring',
                'description': 'Premises shall be continuously monitored for unauthorized physical access.',
                'control_type': 'PHYSICAL',
                'guidance': 'CCTV coverage map, camera screenshots showing retention settings, sample footage, alarm system logs.',
                'freshness_days': 180,
            },
            
            # Technological Controls
            {
                'control_id': 'A.8.5',
                'title': 'Secure authentication',
                'description': 'Secure authentication technologies and procedures shall be implemented based on access restrictions and the topic-specific policy on access control.',
                'control_type': 'TECHNOLOGICAL',
                'guidance': 'MFA configuration screenshots, password policy settings, authentication logs, privileged access management console screenshots.',
                'freshness_days': 180,
            },
            {
                'control_id': 'A.8.12',
                'title': 'Data leakage prevention',
                'description': 'Data leakage prevention measures shall be applied to systems, networks and other devices that process, store or transmit sensitive information.',
                'control_type': 'TECHNOLOGICAL',
                'guidance': 'DLP policy configuration, alert logs, blocked transmission reports, endpoint protection screenshots.',
                'freshness_days': 90,
            },
            {
                'control_id': 'A.8.16',
                'title': 'Monitoring activities',
                'description': 'Networks, systems and applications shall be monitored for anomalous behaviour and appropriate actions taken.',
                'control_type': 'TECHNOLOGICAL',
                'guidance': 'SIEM dashboard screenshots, monitoring rules, sample alerts, incident investigation reports.',
                'freshness_days': 90,
            },
            {
                'control_id': 'A.8.20',
                'title': 'Networks security',
                'description': 'Networks and network devices shall be secured, managed and controlled to protect information in systems and applications.',
                'control_type': 'TECHNOLOGICAL',
                'guidance': 'Firewall ruleset export (sanitized), network segmentation diagram, ACL configurations, port scan results.',
                'freshness_days': 180,
            },
            {
                'control_id': 'A.8.23',
                'title': 'Web filtering',
                'description': 'Access to external websites shall be managed to reduce exposure to malicious content.',
                'control_type': 'TECHNOLOGICAL',
                'guidance': 'Web filter policy configuration, blocked sites categories, access logs, filter bypass request process.',
                'freshness_days': 180,
            },
        ]
        
        controls = []
        for data in controls_data:
            control = Control.objects.create(**data)
            controls.append(control)
            self.stdout.write(self.style.SUCCESS(f'Created control: {control.control_id}'))
        
        # Add sample evidence for 10+ controls
        evidence_data = [
            # A.5.1 - Policies
            {
                'control': controls[3],  # A.5.1
                'evidence_type': 'DOCUMENT',
                'title': 'Information Security Policy v2.1',
                'description': 'Board-approved information security policy, signed by CEO',
                'text_content': 'Policy approved on 2024-01-15, reviewed annually',
                'upload_date': timezone.now().date() - timedelta(days=30),
                'file': 'a.pdf',
            },
            {   
                'control': controls[3],
                'evidence_type': 'SCREENSHOT',
                'title': 'Policy Distribution Email',
                'description': 'Screenshot of company-wide email distributing security policy',
                'upload_date': timezone.now().date() - timedelta(days=25),
                'file': 'security_policy_mail.jpg',
            },
            
            # A.6.3 - Training
            {
                'control': controls[7],  # A.6.3
                'evidence_type': 'DOCUMENT',
                'title': '2024 Security Awareness Training Report',
                'description': 'Annual training completion report showing 98% completion rate',
                'upload_date': timezone.now().date() - timedelta(days=15),
                'file': 'training_report.pdf',
            },
            {
                'control': controls[7],
                'evidence_type': 'SCREENSHOT',
                'title': 'Training Session Screenshot',
                'description': 'Screenshot from live security training session',
                'upload_date': timezone.now().date() - timedelta(days=8),
                'file': 'training.jpg',
            },
            {
                'control': controls[7],
                'evidence_type': 'ATTESTATION',
                'title': 'Training Schedule Attestation',
                'text_content': 'All employees completed security awareness training in Q1 2024. Training included phishing simulation, password best practices, and incident reporting procedures.',
                'description': 'Attestation from HR confirming training completion',
                'upload_date': timezone.now().date() - timedelta(days=10),
                'file': 'attestation_training_report.pdf',
            },
            
            # A.7.4 - CCTV
            {
                'control': controls[9],  # A.7.4
                'evidence_type': 'SCREENSHOT',
                'title': 'CCTV System Configuration',
                'description': 'Screenshot showing 90-day retention setting and camera coverage',
                'upload_date': timezone.now().date() - timedelta(days=60),
                'file': 'camera_coverage_90_days.jpg',
            },
            {
                'control': controls[9],
                'evidence_type': 'DOCUMENT',
                'title': 'Camera Coverage Map',
                'description': 'Floor plan showing placement of 12 security cameras',
                'upload_date': timezone.now().date() - timedelta(days=120),
                'file': 'floor_name.pdf',

            },
            
            # A.8.5 - Authentication
            {
                'control': controls[10],  # A.8.5
                'evidence_type': 'SCREENSHOT',
                'title': 'MFA Enforcement Screenshot',
                'description': 'Azure AD conditional access policy requiring MFA for all users',
                'upload_date': timezone.now().date() - timedelta(days=45),
                'file': 'MFA_enforcement.png',
            },
            {
                'control': controls[10],
                'evidence_type': 'CONFIG',
                'title': 'Password Policy Configuration',
                'text_content': '''Password Policy Settings:
- Minimum length: 12 characters
- Complexity: Required (upper, lower, number, special)
- Maximum age: 90 days
- Password history: 10 passwords
- Account lockout: 5 failed attempts
- Lockout duration: 30 minutes''',
                'description': 'Domain password policy export from Active Directory',
                'upload_date': timezone.now().date() - timedelta(days=40),
                'file': 'domain_password_policy.pdf',
            },
            
            # A.8.12 - DLP
            {
                'control': controls[11],  # A.8.12
                'evidence_type': 'SCREENSHOT',
                'title': 'DLP Policy Dashboard',
                'description': 'Microsoft Purview DLP policies protecting PII and financial data',
                'upload_date': timezone.now().date() - timedelta(days=20),
                'file': 'dlp_policies.jpg',

            },
            {
                'control': controls[11],
                'evidence_type': 'DOCUMENT',
                'title': 'DLP Incident Report - Q4 2024',
                'description': 'Quarterly report showing 15 blocked transmissions, 0 false positives',
                'upload_date': timezone.now().date() - timedelta(days=25),
                'file': 'quarter_report.pdf',

            },
            
            # A.8.16 - Monitoring
            {
                'control': controls[12],  # A.8.16
                'evidence_type': 'SCREENSHOT',
                'title': 'SIEM Dashboard',
                'description': 'Splunk dashboard showing security event monitoring',
                'upload_date': timezone.now().date() - timedelta(days=5),
                'file': 'splunk_dashboard.jpg',

            },
            {
                'control': controls[12],
                'evidence_type': 'LINK',
                'title': 'SIEM Access Link',
                'link': 'https://siem.company.internal/dashboard',
                'description': 'Link to live SIEM monitoring console',
                'upload_date': timezone.now().date() - timedelta(days=5),
            },
            
            # A.8.20 - Network Security
            {
                'control': controls[13],  # A.8.20
                'evidence_type': 'CONFIG',
                'title': 'Firewall Ruleset Summary',
                'text_content': '''Firewall Rules Summary (Sanitized):
- Default deny all inbound
- Allow HTTPS (443) from Internet to DMZ web servers
- Allow DNS (53) to internal DNS servers
- Allow RDP (3389) only from admin VLAN
- Block all traffic from blacklisted countries
- Total rules: 47 active, last reviewed: 2024-12-01''',
                'description': 'Sanitized firewall configuration showing security posture',
                'upload_date': timezone.now().date() - timedelta(days=90),
                'file': 'config.pdf',

            },
            {
                'control': controls[13],
                'evidence_type': 'DOCUMENT',
                'title': 'Network Segmentation Diagram',
                'description': 'VLAN architecture showing separation of prod, dev, DMZ, and guest networks',
                'upload_date': timezone.now().date() - timedelta(days=180),
                'file': 'vlan_architecture.pdf',

            },
            
            # A.8.23 - Web Filtering
            {
                'control': controls[14],  # A.8.23
                'evidence_type': 'SCREENSHOT',
                'title': 'Web Filter Configuration',
                'description': 'Cisco Umbrella policy blocking malware, phishing, and adult content',
                'upload_date': timezone.now().date() - timedelta(days=60),
                'file': 'cisco_umbrella_policy.jpg',
            },
            {
                'control': controls[14],
                'evidence_type': 'ATTESTATION',
                'title': 'Web Filter Effectiveness Statement',
                'text_content': 'Web filtering is enabled for all users. In December 2024, blocked 847 attempts to access malicious sites and 1,203 attempts to access prohibited content. Zero malware infections from web browsing detected.',
                'description': 'Monthly attestation from IT Security team',
                'upload_date': timezone.now().date() - timedelta(days=15),
                'file': 'monthly_attestation.pdf',

            },
            
            # A.5.7 - Threat Intelligence
            {
                'control': controls[4],  # A.5.7
                'evidence_type': 'DOCUMENT',
                'title': 'Q4 2024 Threat Intelligence Report',
                'description': 'Quarterly threat analysis incorporating CISA alerts, vendor bulletins, and industry feeds',
                'upload_date': timezone.now().date() - timedelta(days=10),
                'file': 'threat.pdf',
            },
        ]
        
        # Get fixtures directory
        fixtures_dir = Path(__file__).resolve().parent.parent.parent.parent / 'fixtures'
        
        for ev_data in evidence_data:
            ev_data['uploaded_by'] = user
            
            # Handle file loading from fixtures
            if 'file' in ev_data and isinstance(ev_data['file'], str):
                file_name = ev_data['file']
                file_path = fixtures_dir / file_name
                
                if file_path.exists():
                    with open(file_path, 'rb') as f:
                        ev_data['file'] = ContentFile(f.read(), name=file_name)
                    self.stdout.write(f'  Loaded file: {file_name}')
                else:
                    self.stdout.write(self.style.WARNING(f'  File not found: {file_path}'))
                    ev_data['file'] = None
            
            Evidence.objects.create(**ev_data)
            self.stdout.write(f'  Added evidence: {ev_data["title"]}')
        
        self.stdout.write(self.style.SUCCESS(f'\nSuccessfully loaded {len(controls)} controls and {len(evidence_data)} evidence items'))
        self.stdout.write(self.style.SUCCESS('Demo data ready! Run the development server and visit the dashboard.'))