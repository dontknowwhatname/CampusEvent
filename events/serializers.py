from rest_framework import serializers
from .models import Event, Location, Registration
from organizations.models import Organization
from django.contrib.auth.models import User

class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = ['id', 'name', 'address', 'capacity']

class OrganizationBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = ['id', 'name']

class UserBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name']

class EventListSerializer(serializers.ModelSerializer):
    organizer = OrganizationBasicSerializer(read_only=True)
    location = LocationSerializer(read_only=True)
    registered_count = serializers.SerializerMethodField()
    is_registered = serializers.SerializerMethodField()
    is_bookmarked = serializers.SerializerMethodField()
    
    class Meta:
        model = Event
        fields = [
            'id', 'title', 'description', 'organizer', 'category',
            'start_time', 'end_time', 'location', 'capacity', 'status',
            'is_featured', 'image_url', 'created_at', 'registered_count',
            'is_registered', 'is_bookmarked'
        ]
    
    def get_registered_count(self, obj):
        return obj.registration_set.filter(status='registered').count()
    
    def get_is_registered(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.registration_set.filter(
                user=request.user, 
                status='registered'
            ).exists()
        return False
    
    def get_is_bookmarked(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            from users.models import UserBookmark
            return UserBookmark.objects.filter(
                user=request.user, 
                event=obj
            ).exists()
        return False

class EventDetailSerializer(EventListSerializer):
    registrations = serializers.SerializerMethodField()
    
    class Meta(EventListSerializer.Meta):
        fields = EventListSerializer.Meta.fields + ['video_url', 'updated_at', 'registrations']
    
    def get_registrations(self, obj):
        registrations = obj.registration_set.filter(status='registered')
        return [{
            'id': reg.id,
            'user': UserBasicSerializer(reg.user).data,
            'created_at': reg.created_at,
            'attended': reg.attended
        } for reg in registrations]

class EventCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = [
            'title', 'description', 'organizer', 'category',
            'start_time', 'end_time', 'location', 'capacity',
            'image_url', 'video_url'
        ]
    
    def validate(self, data):
        if data['start_time'] >= data['end_time']:
            raise serializers.ValidationError("开始时间必须早于结束时间")
        return data

class RegistrationSerializer(serializers.ModelSerializer):
    user = UserBasicSerializer(read_only=True)
    event = EventListSerializer(read_only=True)
    
    class Meta:
        model = Registration
        fields = ['id', 'user', 'event', 'status', 'created_at', 'attended']