from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models 
class CustomUser(AbstractUser):
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True, default='profile_pics/default.jpg')


    def __str__(self):
        return self.username
    
    def send_friend_request(self, friend):
        """Отправить запрос в друзья"""
        if self == friend:
            raise ValueError("Нельзя добавить самого себя")
        
        # Проверяем, не существует ли уже связь
        if Friendship.objects.filter(user=self, friend=friend).exists():
            raise ValueError("Запрос уже отправлен")
        
        return Friendship.objects.create(user=self, friend=friend, status='PENDING')
    
    def accept_friend_request(self, user):
        """Принять запрос в друзья"""
        friendship = Friendship.objects.get(user=user, friend=self, status='pending')
        friendship.status = 'accepted'
        friendship.save()
        return friendship
    
    def reject_friend_request(self, user):
        """Отклонить запрос в друзья"""
        friendship = Friendship.objects.get(user=user, friend=self, status='pending')
        friendship.delete()
    
    def get_friends(self):
        """Получить список друзей (принятые запросы)"""
        return Friendship.objects.filter(
            models.Q(friendship_user__friend=self, friendship_user__status='ACCEPTED') |
            models.Q(friendship_friend__user=self, friendship_friend__status='ACCEPTED')
        ).distinct()
    
    def get_pending_requests(self):
        """Получить входящие запросы в друзья"""
        return Friendship.objects.filter(
            friendship_user__friend=self,
            friendship_user__status='PENDING'
        )

class  Friendship(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('ACCEPTED', 'Accepted'),
        ('REJECTED', 'Rejected'),
    ]

    user = models.ForeignKey(CustomUser, related_name='friendship_user', on_delete=models.CASCADE, null=True, blank=True)
    friend = models.ForeignKey(CustomUser, related_name='friendship_friend', on_delete=models.CASCADE, null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'friend')
        indexes = [
            models.Index(fields=['user', 'status']),    
            models.Index(fields=['friend', 'status']),
        ]

    def __str__(self):
        return f"{self.user.username} - {self.friend.username} ({self.status})"
