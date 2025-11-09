from django.urls import path
from books.views import home, BookListView, BookDetailView

app_name = 'books'

urlpatterns = [
    path('', home, name='home'),
    path('books/', BookListView.as_view(), name='book_list'),
    path('books/<int:id>/', BookDetailView.as_view(), name='book_detail'),
]
