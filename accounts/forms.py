from django import forms
from . models import User, OtpCode
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import ReadOnlyPasswordHashField



class UserCreationForm(forms.ModelForm):
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Password confirmation', widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ( 'email', 'phone', "full_name")


    def clean_password2(self):

        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords don't match")
        return password2


    def save(self, commit=True):
        user = super(UserCreationForm, self).save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user






class UserChangeForm(forms.ModelForm):

    password = ReadOnlyPasswordHashField(help_text="you can change password with <a href=\"../password\">this form</a>")

    class Meta:
        model = User
        fields = ( 'email', 'phone', 'full_name' , 'password' , 'last_login')


class UserRegistrationForm(forms.Form):
    email = forms.EmailField()
    full_name = forms.CharField(label="Full Name")
    phone = forms.CharField(label="Phone Number" , max_length=11)
    password = forms.CharField(label="Password", widget=forms.PasswordInput)

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        user = User.objects.filter(phone=phone).exists()
        if user:
            raise ValidationError("Phone number already exists")
        OtpCode.objects.filter(phone=phone).delete()
        return phone

    def clean_email(self):
        email = self.cleaned_data.get('email')
        user = User.objects.filter(email=email).exists()
        if user:
            raise ValidationError("Email already exists")
        return email




class VerifyCodeForm(forms.Form):
    code = forms.IntegerField()



class UserLoginForm(forms.Form):
    phone = forms.CharField(label="Phone Number" , max_length=11)
    password = forms.CharField(label="Password", widget=forms.PasswordInput)