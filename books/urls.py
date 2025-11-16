from django.urls import path
from books.views import index, HomeView,BookListView, BookDetailView, BookReviewView, EditBookReviewView

app_name = 'books'

urlpatterns = [
    path('', index, name='index'),
    path('home/', HomeView.as_view(), name='home'),
    path('books/', BookListView.as_view(), name='book_list'),
    path('books/<int:id>/', BookDetailView.as_view(), name='book_detail'),
    path('books/<int:id>/reviews/', BookReviewView.as_view(), name='add_review'),
    path('books/<int:review_id>/reviews/edit/', EditBookReviewView.as_view(), name='edit_review'),
]
