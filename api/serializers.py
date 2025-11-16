from rest_framework import serializers
from books.models import Book, BookReview
from users.models import CustomUser



class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ["id","title","isbn", "description"]


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email']

class BookReviewSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    book = BookSerializer()

    class Meta:
        model = BookReview
        fields = ['id','comment', 'rating', 'user', 'book']
    

