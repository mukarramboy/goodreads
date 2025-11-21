from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator


from books.models import BookReview
from users.forms import RegistrationForm, EditProfileForm
from users.models import CustomUser, Friendship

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
        messages.error(request, "Invalid username or password.")
        return render(request, 'users/login.html',{'form':form})
    

class ProfileView(LoginRequiredMixin, View):
    def get(self, request):
        user = request.user
        friends = list(user.get_friends().select_related())
        friends_count = len(friends)

        # Получаем отзывы (книга подтягивается JOIN'ом)
        user_reviews = list(
            BookReview.objects
            .filter(user=user)
            .select_related('book')
            .order_by('-id')
        )
        reviews_count = len(user_reviews)

        # Получаем ожидающие заявки
        pending_requests = list(user.get_pending_requests())

        context = {
            'user': user,
            'friends': friends,
            'friends_count': friends_count,
            'user_reviews': user_reviews,
            'reviews_count': reviews_count,
            'pending_requests': pending_requests,
        }
        
        return render(request, 'users/profile.html', context)
    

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
    

class SendFriendRequestView(LoginRequiredMixin, View):
    def post(self, request, user_id):
        friend = get_object_or_404(CustomUser, id=user_id)
        try:
            request.user.send_friend_request(friend)
            messages.success(request, "Friend request sent.")
        except ValueError as e:
            messages.error(request, str(e))
        return redirect('users:profile')
    
class AcceptFriendRequestView(LoginRequiredMixin, View):
    def post(self, request, user_id):
        user = get_object_or_404(CustomUser, id=user_id)
        try:
            request.user.accept_friend_request(user)
            messages.success(request, "Friend request accepted.")
        except Friendship.DoesNotExist:
            messages.error(request, "No such friend request.")
        return redirect('books:home')


class RejectFriendRequestView(LoginRequiredMixin, View):
    def post(self, request, user_id):
        user = get_object_or_404(CustomUser, id=user_id)
        try:
            request.user.reject_friend_request(user)
            messages.success(request, "Friend request rejected.")
        except Friendship.DoesNotExist:
            messages.error(request, "No such friend request.")
        return redirect('books:home')
    

class FindFriendsView(LoginRequiredMixin, View):
    def get(self, request):
        search_query = request.GET.get('q', '')
        user = request.user
        friends = user.get_friends()
        
        users = CustomUser.objects.filter(
            Q(username__icontains=search_query) | Q(first_name__icontains=search_query) | Q(last_name__icontains=search_query)
        ).exclude(
            Q(id=user.id) | Q(id__in=friends)
        )
        paginator = Paginator(users, 10)  
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        context = {
            'page_obj': page_obj,
            'search_query': search_query,
        }
        return render(request, 'users/find_friends.html', context)
    
