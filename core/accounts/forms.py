from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from phonenumber_field.formfields import PhoneNumberField

from accounts.models import Address, Profile


class RegisterForm(UserCreationForm):
    class Meta:
        model = get_user_model()
        fields = ("phone_number",)


class LoginForm(AuthenticationForm):
    username = PhoneNumberField(widget=forms.TextInput)


class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ("title", "province", "city", "postal_code", "full_address")


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("first_name", "last_name")
