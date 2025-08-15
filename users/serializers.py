from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile, UserBookmark
from events.models import Event

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['phone', 'interests', 'created_at']

class UserSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer(source='userprofile', read_only=True)
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'date_joined', 'profile']
        read_only_fields = ['id', 'date_joined']

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True)
    phone = serializers.CharField(required=False, allow_blank=True)
    interests = serializers.JSONField(required=False)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password_confirm', 'first_name', 'last_name', 'phone', 'interests']
    
    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError("密码不匹配")
        return data
    
    def create(self, validated_data):
        # Remove password_confirm and profile fields
        validated_data.pop('password_confirm')
        phone = validated_data.pop('phone', '')
        interests = validated_data.pop('interests', None)
        
        # Create user
        user = User.objects.create_user(**validated_data)
        
        # Create user profile
        UserProfile.objects.create(
            user=user,
            phone=phone,
            interests=interests
        )
        
        return user

class UserBookmarkSerializer(serializers.ModelSerializer):
    event = serializers.SerializerMethodField()
    
    class Meta:
        model = UserBookmark
        fields = ['id', 'event', 'created_at']
    
    def get_event(self, obj):
        from events.serializers import EventListSerializer
        return EventListSerializer(obj.event, context=self.context).data