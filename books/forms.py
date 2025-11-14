from books.models import BookReview
from django import forms


class BookReviewForm(forms.ModelForm):
    class Meta:
        model = BookReview
        fields = ['rating', 'comment']
        widgets = {
            'comment': forms.Textarea(attrs={
                'rows': 4,
                'class': 'textarea textarea-bordered w-full resize-none placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-400',
                'placeholder': 'Write your comment here...'
            }),
            'rating': forms.NumberInput(attrs={
                'min': 1,
                'max': 5,
                'class': 'hidden'  # скрываем стандартный input
            }),
        }
        labels = {
            'comment': 'Your Comment',
            'rating': 'Rating (1-5)',
        }
