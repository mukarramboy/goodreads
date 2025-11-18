from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from books.models import Book, BookReview
from api.serializers import BookSerializer, BookReviewSerializer


class BookDetailAPI(APIView):
    permission_classes = [IsAuthenticated]  
    def get(self, request, id):
        try:
            book = Book.objects.get(id=id)
        except Book.DoesNotExist:
            return Response({"error": "Book not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = BookSerializer(book)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    
class BookListAPI(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        books = Book.objects.all().order_by('id')
        paginator = PageNumberPagination()
        page_obj = paginator.paginate_queryset(books, request)
        serializer = BookSerializer(page_obj, many=True)
        return paginator.get_paginated_response(serializer.data)


class BookReviewDetailAPI(APIView):
    permission_classes = [IsAuthenticated]  
    def get(self, request, id):
        try:
            review = BookReview.objects.get(id=id)
        except BookReview.DoesNotExist:
            return Response({"error": "Review not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = BookReviewSerializer(review)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, id):
        try:
            review = BookReview.objects.get(id=id)
        except BookReview.DoesNotExist:
            return Response({"error": "Review not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = BookReviewSerializer(isinstance=review, data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class BookReviewListAPI(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        reviews = BookReview.objects.all().order_by('id')
        paginator = PageNumberPagination()
        page_obj = paginator.paginate_queryset(reviews, request)
        serializer = BookReviewSerializer(page_obj, many=True)
        return paginator.get_paginated_response(serializer.data)
    
    def post(self, request):
        serializer = BookReviewSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)