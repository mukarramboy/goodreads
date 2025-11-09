from django.test import TestCase
from books.models import Book
from django.urls import reverse

# Create your tests here.
class Books(TestCase):
    def test_no_books(self):
        response = self.client.get(
            reverse('books:book_list'),
        )

        self.assertContains(response, 'No books available.')

    def test_books_list(self):
        Book.objects.create(title='title1', isbn='1234', description="Description1")
        Book.objects.create(title='title2', isbn='5678', description='Description2')
        Book.objects.create(title='title3', isbn='9101', description='Description3')
        Book.objects.create(title='title4', isbn='1112', description='Description4')

        response = self.client.get(
            reverse('books:book_list'),
        )
        books = Book.objects.all()
        for book in books:
            self.assertContains(response, book.title)

    def test_detail_page(self):
        book = Book.objects.create(title='title1', isbn='1234', description="Description1")
        response = self.client.get(
            reverse('books:book_detail', kwargs={'id': book.id}),
        )
        self.assertContains(response, book.title)
        self.assertContains(response, book.isbn)
        self.assertContains(response, book.description)
