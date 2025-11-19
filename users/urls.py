from django.urls import path
from users.views import RegistrationView, LoginView, ProfileView, LogoutView, EditProfileView 
from users import views

app_name = 'users'
urlpatterns = [
    path('register/', RegistrationView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('profile/edit/', EditProfileView.as_view(), name='edit_profile'),

    path('friends/send/<int:user_id>/', views.SendFriendRequestView.as_view(), name='send_friend_request'),
    path('friends/accept/<int:user_id>/', views.AcceptFriendRequestView.as_view(), name='accept_friend_request'),
    path('friends/reject/<int:user_id>/', views.RejectFriendRequestView.as_view(), name='reject_friend_request'),
    path('find-friends/', views.FindFriendsView.as_view(), name='find_friends')
]