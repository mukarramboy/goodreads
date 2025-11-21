from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.core.paginator import Paginator
from django.contrib import messages

from books.models import Book,BookReview, BookAuthor
from books.forms import BookReviewForm
from users.models import CustomUser


from django.db.models import Prefetch, Count, Avg


# Create your views here.

def index(request):
    # Самые популярные книги (по количеству отзывов)
    popular_books = (
        Book.objects
        .annotate(review_count=Count('bookreview'))
        .order_by('-review_count')[:5]
    )

    # Последние отзывы
    latest_reviews = (
        BookReview.objects
        .select_related('user', 'book')
        .order_by('-id')[:5]
    )

    # Топ пользователей (кто написал больше всего отзывов)
    top_users = (
        CustomUser.objects
        .annotate(review_count=Count('bookreview'))
        .order_by('-review_count')[:5]
    )

    # Общая статистика проекта
    stats = {
        'total_users': CustomUser.objects.count(),
        'total_reviews': BookReview.objects.count(),
        'total_books': Book.objects.count(),
    }

    context = {
        'popular_books': popular_books,
        'latest_reviews': latest_reviews,
        'top_users': top_users,
        'stats': stats,
    }

    return render(request, 'index.html', context)

class HomeView(LoginRequiredMixin, View):
    def get(self, request):
        user = request.user
        friends = user.get_friends().values_list('id', flat=True)
        reviews = BookReview.objects.filter(user_id__in=friends).select_related('book', 'user').order_by('-id')
        
        paginator = Paginator(reviews, 9) 
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        pending_requests = user.get_pending_requests()
        
        context = {
            'page_obj': page_obj,
            'pending_requests': pending_requests,
        }
        return render(request, 'home.html', context)
    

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
        reviews_prefetch = Prefetch(
            'bookreview_set',
            queryset=BookReview.objects.select_related('user').order_by('-id')
        )
        
        # Подготавливаем Prefetch для авторов
        authors_prefetch = Prefetch(
            'bookauthor_set',
            queryset=BookAuthor.objects.select_related('author')
        )
        
        book = get_object_or_404(
            Book.objects.annotate(
                total_reviews=Count('bookreview'),
                avg_rating=Avg('bookreview__rating')
            ).prefetch_related(
                reviews_prefetch,
                authors_prefetch
            ),
            id=id
        )
        form = BookReviewForm()
        context = {
            'book': book,
            'reviews': book.bookreview_set.all(),
            'authors': book.bookauthor_set.all(),
            'total_reviews': book.total_reviews,
            'avg_rating': book.avg_rating or 0,
            'form': form
        }
        return render(request, 'books/detail.html', context)
    

class BookReviewView(LoginRequiredMixin, View):
    def get(self, request, id):
        form = BookReviewForm()
        book = Book.objects.get(id=id)
        return render(request, 'books/detail.html', {'form': form, 'book': book})
    
    def post(self, request, id):
        form = BookReviewForm(request.POST)
        print("Form data:", request.POST)
        print("id:", id)
        book = Book.objects.get(id=id)
        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.user = request.user
            review.save()
            return redirect('books:book_detail', id=book.id)
        return render(request, 'books/detail.html', {'form': form, 'book': book})
    

class EditBookReviewView(LoginRequiredMixin, View):
    def get(self, request, id):
        review = BookReview.objects.get(id=id)
        form = BookReviewForm(instance=review)
        return render(request, 'books/edit_review.html', {'form': form, 'review': review})

    def post(self, request, id): 
        review = BookReview.objects.get(id=id)
        if review.user != request.user:
            return redirect('books:book_detail', id=review.book.id)
        form = BookReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            return redirect('books:book_detail', id=review.book.id)
        return render(request, 'books/edit_review.html', {'form': form, 'review': review})
    
    
class DeleteBookReviewView(LoginRequiredMixin, View):
    def post(self, request, id):
        review = BookReview.objects.get(id=id)
        if review.user != request.user:
            return redirect('books:book_detail', id=review.book.id)
        book_id = review.book.id
        review.delete()
        messages.success(request, "Your review has been deleted.")
        return redirect('books:book_detail', id=book_id)