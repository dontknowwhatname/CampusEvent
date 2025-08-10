from django.db import models
from django.contrib.auth.models import User

class Organization(models.Model):
    """Organization model"""
    name = models.CharField(max_length=100, verbose_name='Organization Name')
    admin = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Administrator')
    description = models.TextField(blank=True, null=True, verbose_name='Description')
    is_approved = models.BooleanField(default=False, verbose_name='Approved')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created At')
    
    class Meta:
        verbose_name = 'Organization'
        verbose_name_plural = 'Organizations'
    
    def __str__(self):
        return self.name

class OrganizationMember(models.Model):
    """Organization Member model"""
    ROLE_CHOICES = [
        ('member', 'Member'),
        ('moderator', 'Moderator'),
        ('admin', 'Admin'),
    ]
    
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, verbose_name='Organization')
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='User')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='member', verbose_name='Role')
    joined_at = models.DateTimeField(auto_now_add=True, verbose_name='Joined At')
    
    class Meta:
        verbose_name = 'Organization Member'
        verbose_name_plural = 'Organization Members'
        unique_together = ['organization', 'user']  # 防止重复加入
    
    def __str__(self):
        return f'{self.user.username} - {self.organization.name} ({self.role})'