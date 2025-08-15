from django.shortcuts import render
from django.http import HttpResponse
from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from .models import UserProfile, UserBookmark
from .serializers import (
    UserSerializer, UserRegistrationSerializer, UserBookmarkSerializer
)

# 原有的模板视图保持不变
def login_view(request):
    """登录页面视图"""
    return render(request, 'users/login.html')

def register_view(request):
    """注册页面视图"""
    return render(request, 'users/register.html')

def logout_view(request):
    """登出视图"""
    return HttpResponse("已登出")

def profile_view(request):
    """用户资料视图"""
    return render(request, 'users/profile.html')

def edit_profile(request):
    """编辑资料视图"""
    return render(request, 'users/edit_profile.html')

def dashboard(request):
    """用户仪表板视图"""
    return render(request, 'users/dashboard.html')

def user_settings(request):
    """用户设置视图"""
    return render(request, 'users/settings.html')

# 新增的API视图
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register_api(request):
    """用户注册API"""
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        
        # 生成JWT token
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'user': UserSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login_api(request):
    """用户登录API"""
    username = request.data.get('username')
    password = request.data.get('password')
    
    if not username or not password:
        return Response({
            'error': '用户名和密码不能为空'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    user = authenticate(username=username, password=password)
    
    if user:
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        })
    
    return Response({
        'error': '用户名或密码错误'
    }, status=status.HTTP_401_UNAUTHORIZED)

class UserViewSet(viewsets.ModelViewSet):
    """用户API视图集"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        # 用户只能访问自己的信息
        return User.objects.filter(id=self.request.user.id)
    
    @action(detail=False, methods=['get', 'put', 'patch'])
    def profile(self, request):
        """用户资料"""
        user = request.user
        
        if request.method == 'GET':
            serializer = UserSerializer(user)
            return Response(serializer.data)
        
        elif request.method in ['PUT', 'PATCH']:
            serializer = UserSerializer(user, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                
                # 更新用户资料
                profile_data = request.data.get('profile', {})
                if profile_data:
                    profile, created = UserProfile.objects.get_or_create(user=user)
                    for key, value in profile_data.items():
                        setattr(profile, key, value)
                    profile.save()
                
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def bookmarks(self, request):
        """用户收藏的事件"""
        bookmarks = UserBookmark.objects.filter(user=request.user)
        serializer = UserBookmarkSerializer(bookmarks, many=True, context={'request': request})
        return Response(serializer.data)