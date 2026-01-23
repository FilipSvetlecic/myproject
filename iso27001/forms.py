from django import forms
from .models import Evidence


class EvidenceForm(forms.ModelForm):
    class Meta:
        model = Evidence
        fields = ['evidence_type', 'title', 'description', 'file', 'link', 'text_content', 'upload_date']
        widgets = {
            'evidence_type': forms.Select(attrs={'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'file': forms.FileInput(attrs={'class': 'form-control'}),
            'link': forms.URLInput(attrs={'class': 'form-control'}),
            'text_content': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'upload_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
        
    def clean(self):
        cleaned_data = super().clean()
        evidence_type = cleaned_data.get('evidence_type')
        file = cleaned_data.get('file')
        link = cleaned_data.get('link')
        text_content = cleaned_data.get('text_content')
        
        # Validate that appropriate fields are filled based on type
        if evidence_type in ['DOCUMENT', 'SCREENSHOT'] and not file:
            self.add_error('file', 'File is required for this evidence type.')
        
        if evidence_type == 'LINK' and not link:
            self.add_error('link', 'URL is required for link evidence.')
        
        if evidence_type in ['CONFIG', 'ATTESTATION'] and not text_content:
            self.add_error('text_content', 'Text content is required for this evidence type.')
        
        return cleaned_data