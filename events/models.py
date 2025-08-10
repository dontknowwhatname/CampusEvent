from django.db import models
from django.contrib.auth.models import User
from organizations.models import Organization

class Location(models.Model):
    """Location model"""
    name = models.CharField(max_length=100, verbose_name='Location Name')
    address = models.TextField(verbose_name='Address')
    capacity = models.IntegerField(default=0, verbose_name='Capacity')
    
    class Meta:
        verbose_name = 'Location'
        verbose_name_plural = 'Locations'
    
    def __str__(self):
        return self.name

class Event(models.Model):
    """Event model"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    
    CATEGORY_CHOICES = [
        ('conference', 'Conference'),
        ('workshop', 'Workshop'),
        ('seminar', 'Seminar'),
        ('social', 'Social Event'),
        ('sports', 'Sports Event'),
        ('cultural', 'Cultural Event'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='Title')
    description = models.TextField(verbose_name='Description')
    organizer = models.ForeignKey(Organization, on_delete=models.CASCADE, verbose_name='Organizer')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, verbose_name='Category')
    start_time = models.DateTimeField(verbose_name='Start Time')
    end_time = models.DateTimeField(verbose_name='End Time')
    location = models.ForeignKey(Location, on_delete=models.CASCADE, verbose_name='Location')
    capacity = models.IntegerField(default=0, verbose_name='Capacity')
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending', verbose_name='Status')
    is_featured = models.BooleanField(default=False, verbose_name='Featured')
    image_url = models.URLField(blank=True, null=True, verbose_name='Image URL')
    video_url = models.URLField(blank=True, null=True, verbose_name='Video URL')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created At')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Updated At')
    
    class Meta:
        verbose_name = 'Event'
        verbose_name_plural = 'Events'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title

class Registration(models.Model):
    """Registration model"""
    STATUS_CHOICES = [
        ('registered', 'Registered'),
        ('cancelled', 'Cancelled'),
        ('waitlisted', 'Waitlisted'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='User')
    event = models.ForeignKey(Event, on_delete=models.CASCADE, verbose_name='Event')
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='registered', verbose_name='Status')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Registration Time')
    attended = models.BooleanField(default=False, verbose_name='Attended')
    
    class Meta:
        verbose_name = 'Registration'
        verbose_name_plural = 'Registrations'
        unique_together = ['user', 'event']
    
    def __str__(self):
        return f'{self.user.username} - {self.event.title}'