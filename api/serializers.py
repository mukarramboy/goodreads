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
    user = UserSerializer(read_only=True)
    book = BookSerializer(read_only=True)
    book_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = BookReview
        fields = ['id','comment', 'rating', 'user', 'book', 'book_id']

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
