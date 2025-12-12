from django import forms
from api.models import AIResponse
from django.conf import settings

class AIChatForm(forms.ModelForm):
    prompt = forms.CharField(widget=forms.TextInput(attrs={'class': "form-control", "placeholder": "Ask AI"}), max_length=200)
    class Meta:
        model = AIResponse
        fields = ['prompt', 'user']
        widgets = {
            'user': forms.HiddenInput()
        }