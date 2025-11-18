from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages


from users.forms import RegistrationForm, EditProfileForm,FriendRequestForm
from users.models import CustomUser, FriendRequest

class RegistrationView(View):
    def get(self, request):
        form = RegistrationForm()
        return render(request, 'users/register.html', {'form': form})

    def post(self, request):
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users:login')
        context = {'form': form}

        return render(request, 'users/register.html', context)


class LoginView(View):
    def get(self,request):
        form = AuthenticationForm()
        return render(request, 'users/login.html', {'form': form})
    
    def post(self,request):
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.get_full_name() or user.username}!")
            return redirect('books:home')
        return render(request, 'users/login.html',{'form':form})
    

class ProfileView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'users/profile.html', {'user': request.user})
    

class LogoutView(LoginRequiredMixin, View):
    def get(self, request):
        logout(request)
        messages.info(request, "You have successfully logged out.")  
        return redirect('users:login')

class EditProfileView(LoginRequiredMixin, View):
    def get(self, request):
        form = EditProfileForm(instance=request.user)
        return render(request, 'users/edit_profile.html', {'form': form})

    def post(self, request):
        form = EditProfileForm(data=request.POST, instance=request.user, files=request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated.")
            return redirect('users:profile')
        return render(request, 'users/edit_profile.html', {'form': form})
    

class FriendRequestView(LoginRequiredMixin, View):
    def get(self, request):
        form = FriendRequestForm()
        return render(request, 'friend_request.html', {'form': form})

    def post(self, request):
        form = FriendRequestForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['to_user_username']
            try:
                to_user = CustomUser.objects.get(username=username)
            except CustomUser.DoesNotExist:
                form.add_error('to_user_username', 'User does not exist.')
                return render(request, 'friend_request.html', {'form': form})
            friend_request = form.save(commit=False)
            friend_request.from_user = request.user
            friend_request.to_user = to_user
            friend_request.save()
            messages.success(request, "Friend request sent.")
            return redirect('users:profile')
        return render(request, 'friend_request.html', {'form': form})

class FriendRequestListView(LoginRequiredMixin, View):
    def get(self, request):
        received_requests = FriendRequest.objects.filter(to_user=request.user, status=FriendRequest.Status.PENDING)
        sent_requests = FriendRequest.objects.filter(from_user=request.user, status=FriendRequest.Status.PENDING)
        context = {
            'received_requests': received_requests,
            'sent_requests': sent_requests,
        }
        return render(request, 'friend_request_list.html', context)
    
    def post(self, request, id, action):
        friend_request = FriendRequest.objects.get(id=id, to_user=request.user)
        if action == 'accept':
            friend_request.status = FriendRequest.Status.ACCEPTED
            friend_request.save()
            messages.success(request, "Friend request accepted.")
        elif action == 'reject':
            friend_request.status = FriendRequest.Status.REJECTED
            friend_request.save()
            messages.info(request, "Friend request rejected.")
        return redirect('books:home')