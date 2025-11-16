from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from books.models import Book, BookReview
from api.serializers import BookSerializer, BookReviewSerializer



class BookReviewDetailAPI(APIView):
    permission_classes = [IsAuthenticated]  
    def get(self, request, id):
        try:
            review = BookReview.objects.get(id=id)
        except BookReview.DoesNotExist:
            return Response({"error": "Review not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = BookReviewSerializer(review)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    

class BookReviewListAPI(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        reviews = BookReview.objects.all().order_by('id')
        paginator = PageNumberPagination()
        page_obj = paginator.paginate_queryset(reviews, request)
        serializer = BookReviewSerializer(page_obj, many=True)
        return paginator.get_paginated_response(serializer.data)
