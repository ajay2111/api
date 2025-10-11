from django import forms
from django.contrib.auth import forms as admin_forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserChangeForm as BaseUserChangeForm


User = get_user_model()

class UserCreationForm(BaseUserChangeForm):
    class Meta(BaseUserChangeForm.Meta):
        model = User
        fields = ("first_name", "last_name", "username", "email")


class UserChangeForm(admin_forms.UserChangeForm):
    class Meta(admin_forms.UserChangeForm.Meta):
        model = User
        fields = ("first_name", "last_name", "username", "email")

        error_messages = {
            "username": {
                "unique": "A user with that username already exists.",
            },
            "email": {
                "unique": "A user with that email address already exists.",
            },
        }


        def clean_email(self):
            email = self.cleaned_data["email"]
            try:
                User.objects.get(email=email)
            except User.DoesNotExist:
                return email
            raise forms.ValidationError(
                self.fields["email"].error_messages["unique"],
                code="unique",
            )
        
        def clean_username(self):
            username = self.cleaned_data["username"]
            try:
                User.objects.get(username=username)
            except User.DoesNotExist:
                return username
            raise forms.ValidationError(
                self.fields["username"].error_messages["unique"],
                code="unique",
            )   