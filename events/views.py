from django.shortcuts import render
from django.http import HttpResponse
from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Event, Location, Registration
from .serializers import (
    EventListSerializer, EventDetailSerializer, EventCreateUpdateSerializer,
    LocationSerializer, RegistrationSerializer
)
from users.models import UserBookmark

# 原有的模板视图保持不变
def index(request):
    """首页视图"""
    return render(request, 'index.html')

def event_list(request):
    """事件列表视图"""
    return render(request, 'index.html')

def event_detail(request, event_id):
    """事件详情视图"""
    return HttpResponse(f"事件详情页面 - 事件ID: {event_id}")

def register_event(request, event_id):
    """注册事件视图"""
    return HttpResponse(f"注册事件 {event_id}")

def create_event(request):
    """创建事件视图"""
    return HttpResponse("创建事件页面")

def edit_event(request, event_id):
    """编辑事件视图"""
    return HttpResponse(f"编辑事件 {event_id}")

def my_events(request):
    """我的事件视图"""
    return HttpResponse("我的事件页面")

def bookmarked_events(request):
    """收藏的事件视图"""
    return HttpResponse("收藏的事件页面")

# 新增的API视图集
class EventViewSet(viewsets.ModelViewSet):
    """事件API视图集"""
    queryset = Event.objects.all()
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'status', 'is_featured', 'organizer']
    search_fields = ['title', 'description']
    ordering_fields = ['start_time', 'created_at', 'title']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return EventListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return EventCreateUpdateSerializer
        return EventDetailSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [permissions.IsAuthenticated]
        else:
            permission_classes = [permissions.AllowAny]
        return [permission() for permission in permission_classes]
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def register(self, request, pk=None):
        """报名事件"""
        event = self.get_object()
        
        # 检查是否已经报名
        if Registration.objects.filter(user=request.user, event=event).exists():
            return Response({'error': '您已经报名了这个事件'}, status=status.HTTP_400_BAD_REQUEST)
        
        # 检查容量
        registered_count = Registration.objects.filter(event=event, status='registered').count()
        if registered_count >= event.capacity:
            # 加入等待列表
            registration = Registration.objects.create(
                user=request.user,
                event=event,
                status='waitlisted'
            )
            return Response({'message': '事件已满，您已加入等待列表', 'status': 'waitlisted'})
        
        # 创建报名记录
        registration = Registration.objects.create(
            user=request.user,
            event=event,
            status='registered'
        )
        
        serializer = RegistrationSerializer(registration)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['delete'], permission_classes=[permissions.IsAuthenticated])
    def unregister(self, request, pk=None):
        """取消报名"""
        event = self.get_object()
        
        try:
            registration = Registration.objects.get(user=request.user, event=event)
            registration.delete()
            return Response({'message': '取消报名成功'}, status=status.HTTP_200_OK)
        except Registration.DoesNotExist:
            return Response({'error': '您没有报名这个事件'}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def bookmark(self, request, pk=None):
        """收藏事件"""
        event = self.get_object()
        
        bookmark, created = UserBookmark.objects.get_or_create(
            user=request.user,
            event=event
        )
        
        if created:
            return Response({'message': '收藏成功'}, status=status.HTTP_201_CREATED)
        else:
            return Response({'message': '已经收藏过了'}, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['delete'], permission_classes=[permissions.IsAuthenticated])
    def unbookmark(self, request, pk=None):
        """取消收藏"""
        event = self.get_object()
        
        try:
            bookmark = UserBookmark.objects.get(user=request.user, event=event)
            bookmark.delete()
            return Response({'message': '取消收藏成功'}, status=status.HTTP_200_OK)
        except UserBookmark.DoesNotExist:
            return Response({'error': '您没有收藏这个事件'}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def my_events(self, request):
        """我的事件（我报名的）"""
        registrations = Registration.objects.filter(user=request.user, status='registered')
        events = [reg.event for reg in registrations]
        
        page = self.paginate_queryset(events)
        if page is not None:
            serializer = EventListSerializer(page, many=True, context={'request': request})
            return self.get_paginated_response(serializer.data)
        
        serializer = EventListSerializer(events, many=True, context={'request': request})
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def bookmarked(self, request):
        """我收藏的事件"""
        bookmarks = UserBookmark.objects.filter(user=request.user)
        events = [bookmark.event for bookmark in bookmarks]
        
        page = self.paginate_queryset(events)
        if page is not None:
            serializer = EventListSerializer(page, many=True, context={'request': request})
            return self.get_paginated_response(serializer.data)
        
        serializer = EventListSerializer(events, many=True, context={'request': request})
        return Response(serializer.data)

class LocationViewSet(viewsets.ModelViewSet):
    """地点API视图集"""
    queryset = Location.objects.all()
    serializer_class = LocationSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]