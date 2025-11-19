from django.db import models
from users.models import CustomUser
from django.core.validators import MaxValueValidator, MinValueValidator


class Author(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Book(models.Model):
    title = models.CharField(max_length=255)
    isbn = models.CharField(max_length=13, unique=True)
    description = models.TextField()
    book_picture = models.ImageField(upload_to='book_pictures/', default='book_pictures/default.png')
    created_at = models.DateTimeField(auto_now_add=True)  # Добавляем это
    updated_at = models.DateTimeField(auto_now=True)      # И это
    


    def __str__(self):
        return f"{self.title}"
    

class BookAuthor(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    email = models.EmailField()

    class Meta:
        unique_together = ('book', 'author')

    def __str__(self):
        return f"{self.book.title} - {self.author.first_name} {self.author.last_name}"
    

class BookReview(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    comment = models.TextField()
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )

    def __str__(self):
        return f"Review for {self.book.title} - Rating: {self.rating}"