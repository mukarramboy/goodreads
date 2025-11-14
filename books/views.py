from django.shortcuts import render, redirect
from django.views import View

from books.models import Book,BookReview
from books.forms import BookReviewForm
from django.core.paginator import Paginator

# Create your views here.

def index(request):
    return render(request, 'index.html')

def home(request):
    reviews = BookReview.objects.all()
    
    return render(request, 'home.html', {'reviews': reviews})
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
        form = BookReviewForm()
        return render(request, 'books/detail.html', {'form': form, 'book': book})
    

class BookReviewView(View):
    def get(self, request, id):
        form = BookReviewForm()
        book = Book.objects.get(id=id)
        return render(request, 'books/detail.html', {'form': form, 'book': book})
    
    def post(self, request, id):
        form = BookReviewForm(request.POST)
        book = Book.objects.get(id=id)
        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.user = request.user
            review.save()
            return redirect('books:book_detail', id=book.id)
        return render(request, 'books/detail.html', {'form': form, 'book': book})
    

class EditBookReviewView(View):
    def get(self, request, review_id):
        return 

    def post(self, request, review_id): 
        pass  # To be implemented