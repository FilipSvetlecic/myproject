# Generated migration to add user support to evidence

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models
from django.contrib.auth.hashers import make_password


def create_admin_user(apps, schema_editor):
    """Create or get the admin user"""
    User = apps.get_model('auth', 'User')
    user, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@example.com',
            'is_staff': True,
            'is_superuser': True,
            'password': make_password('admin123'),
        }
    )


def link_evidence_to_user(apps, schema_editor):
    """Link all existing evidence to the admin user"""
    User = apps.get_model('auth', 'User')
    Evidence = apps.get_model('iso27001', 'Evidence')
    
    try:
        admin_user = User.objects.get(username='admin')
        Evidence.objects.all().update(uploaded_by_id=admin_user.id)
    except User.DoesNotExist:
        # This shouldn't happen, but handle it gracefully
        pass


class Migration(migrations.Migration):

    dependencies = [
        ('iso27001', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RunPython(create_admin_user),
        migrations.AlterField(
            model_name='evidence',
            name='uploaded_by',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL),
        ),
        migrations.RunPython(link_evidence_to_user),
    ]
