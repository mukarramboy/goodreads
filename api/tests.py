from rest_framework.test import APITestCase
from books.models import Book, BookReview
from users.models import CustomUser
from rest_framework.reverse import reverse


class BookReviewAPITestCase(APITestCase):
    def setUp(self):
        self.user = CustomUser.objects.create_user(username='testuser', password='testpass')
        self.user.set_password('testpass')
        self.user.save()
        self.client.login(username='testuser', password='testpass')
        self.book = Book.objects.create(title='Test Book', description='A book for testing.', isbn='1234567890')
        self.review = BookReview.objects.create(book=self.book, user=self.user, rating=5, comment='Great book!')

    def test_book_review_detail(self):
        response = self.client.get(reverse('api:review-detail', kwargs={'id': self.review.id}))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['id'], self.review.id)
        self.assertEqual(response.data['comment'], 'Great book!')
        self.assertEqual(response.data['rating'], 5)
        self.assertEqual(response.data['user']['id'], self.user.id)
        self.assertEqual(response.data['book']['id'], self.book.id)

    def test_book_review_list(self):
        br = BookReview.objects.create(book=self.book, user=self.user, rating=4, comment='Good read.')
        response = self.client.get(reverse('api:review-list'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 4)
        self.assertEqual(response.data['results'][1]['id'], br.id)
        self.assertEqual(response.data['results'][0]['id'], self.review.id)
        self.assertEqual(response.data['results'][0]['comment'], 'Great book!')
        self.assertEqual(response.data['results'][1]['comment'], 'Good read.')
        self.assertEqual(response.data['results'][0]['rating'], 5)
        self.assertEqual(response.data['results'][1]['rating'], 4)
        self.assertEqual(response.data['results'][0]['user']['id'], self.user.id)
        self.assertEqual(response.data['results'][1]['user']['id'], self.user.id)
        
