from django.contrib import admin
from .models import Book, Author, BookAuthor, BookReview


class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'isbn')
    search_fields = ('title', 'isbn')

class AuthorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name')
    search_fields = ('first_name', 'last_name')

class BookAuthorAdmin(admin.ModelAdmin):
    list_display = ('book', 'author', 'email')
    search_fields = ('book__title', 'author__first_name', 'author__last_name', 'email')

class BookReviewAdmin(admin.ModelAdmin):
    list_display = ('book', 'user', 'rating')
    search_fields = ('book__title', 'user__username')
    list_filter = ('rating',)

admin.site.register(Book, BookAdmin)
admin.site.register(Author, AuthorAdmin)
admin.site.register(BookAuthor, BookAuthorAdmin)
admin.site.register(BookReview, BookReviewAdmin)
