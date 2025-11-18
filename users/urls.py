from django.urls import path
from users.views import RegistrationView, LoginView, ProfileView, LogoutView, EditProfileView ,FriendRequestView, FriendRequestListView

app_name = 'users'

urlpatterns = [
    path('register/', RegistrationView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('profile/edit/', EditProfileView.as_view(), name='edit_profile'),
    path('friend-request/', FriendRequestView.as_view(), name='friend_request'),
    path('friend-requests/', FriendRequestListView.as_view(), name='friend_requests'),
    path(
    "friend-requests/<int:id>/<str:action>/",
    FriendRequestListView.as_view(),
    name="friend_request_action"
),

]