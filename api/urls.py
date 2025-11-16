from django.urls import path

from api.views import BookReviewDetailAPI, BookReviewListAPI

app_name = 'api'

urlpatterns = [
    path('reviews/<int:id>/', BookReviewDetailAPI.as_view(), name='review-detail'),
    path('reviews/', BookReviewListAPI.as_view(), name='review-list'),
]   