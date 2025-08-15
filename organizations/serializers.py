from rest_framework import serializers
from .models import Organization, OrganizationMember
from django.contrib.auth.models import User

class UserBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name']

class OrganizationListSerializer(serializers.ModelSerializer):
    admin = UserBasicSerializer(read_only=True)
    member_count = serializers.SerializerMethodField()
    is_member = serializers.SerializerMethodField()
    
    class Meta:
        model = Organization
        fields = ['id', 'name', 'admin', 'description', 'is_approved', 'created_at', 'member_count', 'is_member']
    
    def get_member_count(self, obj):
        return obj.organizationmember_set.count()
    
    def get_is_member(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.organizationmember_set.filter(user=request.user).exists()
        return False

class OrganizationDetailSerializer(OrganizationListSerializer):
    members = serializers.SerializerMethodField()
    events = serializers.SerializerMethodField()
    
    class Meta(OrganizationListSerializer.Meta):
        fields = OrganizationListSerializer.Meta.fields + ['members', 'events']
    
    def get_members(self, obj):
        members = obj.organizationmember_set.all()
        return [{
            'id': member.id,
            'user': UserBasicSerializer(member.user).data,
            'role': member.role,
            'joined_at': member.joined_at
        } for member in members]
    
    def get_events(self, obj):
        from events.serializers import EventListSerializer
        events = obj.event_set.all()[:5]  # 最近5个事件
        return EventListSerializer(events, many=True, context=self.context).data

class OrganizationCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = ['name', 'description']

class OrganizationMemberSerializer(serializers.ModelSerializer):
    user = UserBasicSerializer(read_only=True)
    organization = OrganizationListSerializer(read_only=True)
    
    class Meta:
        model = OrganizationMember
        fields = ['id', 'user', 'organization', 'role', 'joined_at']