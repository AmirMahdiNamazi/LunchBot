from  django.forms import*
from .models import*

class AccountForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Name', required=True, max_length=100)
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Username', required=True, max_length=100)
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Email', required=True, max_length=100)
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Password', required=True, max_length=100)
    
    skill = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Skill Level',required=True, max_length=100)
    class Meta:
        model = Account
        fields = ['name', 'username', 'email', 'password', 'skill']
        
        
class LoginForm(forms.ModelForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Username', required=True, max_length=100)
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Password', required=True, max_length=100)
    
        
class UpdateAccountForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Name', required=True, max_length=100)
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Username', required=True, max_length=100)
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Email', required=True, max_length=100)
    skill = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Skill Level', required=True, max_length=100)
    class Meta:
        model = Account
        fields = ['name', 'username', 'email', 'skill']
        
class ChangePasswordForm(forms.ModelForm):
    old_password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
    }), placeholder='Old Password', required=True, max_length=100)
    new_password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
    }), placeholder='New Password', required=True, max_length=100)
    confirm_new_password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
    }), placeholder='Confirm New Password', required=True, max_length=100)
    class Meta:
        model = Account
        fields = ['old_password', 'new_password', 'confirm_new_password']
        
class ResetPasswordForm(forms.ModelForm):
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Email', required=True, max_length=100)
    class Meta:
        model = Account
        fields = ['email']
        
class SetNewPasswordForm(forms.ModelForm):
    new_password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
    }), placeholder='New Password', required=True, max_length=100)
    confirm_new_password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
    }), placeholder='Confirm New Password', required=True, max_length=100)
    class Meta:
        model = Account
        fields = ['new_password', 'confirm_new_password']
        
class DeleteAccountForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Password', required=True, max_length=100)
    class Meta:
        model = Account
        fields = ['password']
        
class SkillUpdateForm(forms.ModelForm):
    skill = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
    }), placeholder='Your Skill Level', required=True, max_length=100)
    class Meta:
        model = Account
        fields = ['skill']
        
