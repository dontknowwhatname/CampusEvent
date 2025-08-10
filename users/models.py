from django.db import models
from django.contrib.auth.models import User
from events.models import Event

class UserProfile(models.Model):
    """User Profile model extending Django's built-in User model"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='User')
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name='Phone Number')
    interests = models.JSONField(blank=True, null=True, verbose_name='Interests')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created At')
    
    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'
    
    def __str__(self):
        return f'{self.user.username} Profile'

class UserBookmark(models.Model):
    """User Bookmark model for saving favorite events"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='User')
    event = models.ForeignKey(Event, on_delete=models.CASCADE, verbose_name='Event')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created At')
    
    class Meta:
        verbose_name = 'User Bookmark'
        verbose_name_plural = 'User Bookmarks'
        unique_together = ['user', 'event']  # 防止重复收藏
    
    def __str__(self):
        return f'{self.user.username} - {self.event.title}'