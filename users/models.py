from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models import Q

class CustomUser(AbstractUser):
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True, default='profile_pics/default.jpg')

    def __str__(self):
        return self.username
    
    def send_friend_request(self, friend):
        """Отправить запрос в друзья"""
        if self == friend:
            raise ValueError("Нельзя добавить самого себя")
        
        if Friendship.objects.filter(user=self, friend=friend).exists():
            raise ValueError("Запрос уже отправлен")
        
        return Friendship.objects.create(user=self, friend=friend, status='PENDING')
    
    def accept_friend_request(self, user):
        """Принять запрос в друзья"""
        friendship = Friendship.objects.get(user=user, friend=self, status='PENDING')
        friendship.status = 'ACCEPTED'
        friendship.save()
        return friendship
    
    def reject_friend_request(self, user):
        """Отклонить запрос в друзья"""
        friendship = Friendship.objects.get(user=user, friend=self, status='PENDING')
        friendship.delete()
    
    def get_friends(self):
        friend_ids = Friendship.objects.filter(
        Q(user=self, status='ACCEPTED') | Q(friend=self, status='ACCEPTED')
        ).values_list('user_id', 'friend_id')
    
    # Собираем все ID, кроме своего
        all_friend_ids = set()
        for user_id, friend_id in friend_ids:
            if user_id != self.id:
                all_friend_ids.add(user_id)
            if friend_id != self.id:
                all_friend_ids.add(friend_id)
        
        return CustomUser.objects.filter(id__in=all_friend_ids)
        
    
    def get_pending_requests(self):
        """Получить входящие запросы в друзья"""
        return CustomUser.objects.filter(
            friendship_user__friend=self,
            friendship_user__status='PENDING'
        )


class Friendship(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('ACCEPTED', 'Accepted'),
        ('REJECTED', 'Rejected'),
    ]

    user = models.ForeignKey(CustomUser, related_name='friendship_user', on_delete=models.CASCADE)
    friend = models.ForeignKey(CustomUser, related_name='friendship_friend', on_delete=models.CASCADE)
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