from django.shortcuts import render
from django.views import View

from books.models import Book
from django.core.paginator import Paginator

# Create your views here.

def index(request):
    return render(request, 'index.html')

def home(request):
    return render(request, 'books/home.html')
class BookListView(View):
    def get(self, request):
        search_query = request.GET.get('q', '')
        books = Book.objects.filter(title__icontains=search_query)
        paginator = Paginator(books, 5)  # Show 5 books per page
        
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        return render(request, 'books/list.html', {'page_obj': page_obj})
    

class BookDetailView(View):
    def get(self, request, id):
        book = Book.objects.get(id=id)
        return render(request, 'books/detail.html', {'book': book})