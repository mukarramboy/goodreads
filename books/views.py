from django.shortcuts import render, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.views.generic import ListView

from books.models import Book,BookReview
from books.forms import BookReviewForm
from django.core.paginator import Paginator
from django.contrib import messages

# Create your views here.

def index(request):
    return render(request, 'index.html')

class HomeView(LoginRequiredMixin, ListView):
    model = BookReview
    template_name = 'home.html'
    context_object_name = 'friend_reviews'
    paginate_by = 9
    login_url = 'login'
    
    def get_queryset(self):
        customer = self.request.user.customer
        friends = customer.get_friends()
        
        return BookReview.objects.filter(
            customer__in=friends
        ).select_related('book', 'customer').order_by('-created_at')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        customer = self.request.user.customer
        
        # Входящие запросы в друзья
        context['pending_requests'] = customer.get_pending_requests()
        
        return context
    
    
# class HomeView(View):
#     def get(self, request):
#         reviews = BookReview.objects.all()
#         paginator = Paginator(reviews, 5) 
#         page_number = request.GET.get('page')
#         page_obj = paginator.get_page(page_number)
#         return render(request, 'home.html', {'page_obj': page_obj})
    

class BookListView(View):
    def get(self, request):
        search_query = request.GET.get('q', '')
        books = Book.objects.filter(title__icontains=search_query)
        paginator = Paginator(books, 5) 
        
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        return render(request, 'books/list.html', {'page_obj': page_obj})
    

class BookDetailView(View):
    def get(self, request, id):
        book = Book.objects.get(id=id)
        form = BookReviewForm()
        return render(request, 'books/detail.html', {'form': form, 'book': book})
    

class BookReviewView(LoginRequiredMixin, View):
    def get(self, request, id):
        form = BookReviewForm()
        book = Book.objects.get(id=id)
        return render(request, 'books/detail.html', {'form': form, 'book': book})
    
    def post(self, request, id):
        form = BookReviewForm(request.POST)
        book = Book.objects.get(id=id)
        if form.is_valid():
            review = form.save()
            review.book = book
            review.user = request.user
            review.save()
            return redirect('books:book_detail', id=book.id)
        return render(request, 'books/detail.html', {'form': form, 'book': book})
    

class EditBookReviewView(LoginRequiredMixin, View):
    def get(self, request, review_id):
        review = BookReview.objects.get(id=review_id)
        form = BookReviewForm(instance=review)
        return render(request, 'books/edit_review.html', {'form': form, 'review': review})

    def post(self, request, review_id): 
        review = BookReview.objects.get(id=review_id)
        if review.user != request.user:
            return redirect('books:book_detail', id=review.book.id)
        form = BookReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            return redirect('books:book_detail', id=review.book.id)
        return render(request, 'books/edit_review.html', {'form': form, 'review': review})
    
    
class DeleteBookReviewView(LoginRequiredMixin, View):
    def post(self, request, review_id):
        review = BookReview.objects.get(id=review_id)
        if review.user != request.user:
            return redirect('books:book_detail', id=review.book.id)
        book_id = review.book.id
        review.delete()
        messages.success(request, "Your review has been deleted.")
        return redirect('books:book_detail', id=book_id)