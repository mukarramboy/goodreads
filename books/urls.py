from django.urls import path
from books.views import index, BookListView, BookDetailView

app_name = 'books'

urlpatterns = [
    path('', index, name='home'),
    path('home/', index, name='home'),
    path('books/', BookListView.as_view(), name='book_list'),
    path('books/<int:id>/', BookDetailView.as_view(), name='book_detail'),
]
