from django import forms
from users.models import CustomUser, FriendRequest


class RegistrationForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password']

    def save(self, commit = True):
        user = super().save(commit)
        user.set_password(self.cleaned_data['password'])
        user.save()
        return user
    
class EditProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'first_name', 'last_name', 'profile_picture']


class FriendRequestForm(forms.ModelForm):
    to_user_username = forms.CharField(label='To User Username')

    class Meta:
        model = FriendRequest
        fields = ['to_user_username']