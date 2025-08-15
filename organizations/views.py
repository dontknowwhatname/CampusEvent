from django.shortcuts import render
from django.http import HttpResponse
from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Organization, OrganizationMember
from .serializers import (
    OrganizationListSerializer, OrganizationDetailSerializer,
    OrganizationCreateUpdateSerializer, OrganizationMemberSerializer
)

# 原有的模板视图保持不变
def organization_list(request):
    """组织列表视图"""
    return render(request, 'organizations/organization_list.html')

def organization_detail(request, org_id):
    """组织详情视图"""
    return render(request, 'organizations/organization_detail.html', {'org_id': org_id})

def create_organization(request):
    """创建组织视图"""
    return render(request, 'organizations/create_organization.html')

def join_organization(request, org_id):
    """加入组织视图"""
    return HttpResponse(f"加入组织 {org_id}")

def organization_members(request, org_id):
    """组织成员视图"""
    return render(request, 'organizations/organization_members.html', {'org_id': org_id})

def organization_events(request, org_id):
    """组织事件视图"""
    return render(request, 'organizations/organization_events.html', {'org_id': org_id})

def my_organizations(request):
    """我的组织视图"""
    return render(request, 'organizations/my_organizations.html')

# 新增的API视图集
class OrganizationViewSet(viewsets.ModelViewSet):
    """组织API视图集"""
    queryset = Organization.objects.filter(is_approved=True)
    
    def get_serializer_class(self):
        if self.action == 'list':
            return OrganizationListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return OrganizationCreateUpdateSerializer
        return OrganizationDetailSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [permissions.IsAuthenticated]
        else:
            permission_classes = [permissions.AllowAny]
        return [permission() for permission in permission_classes]
    
    def perform_create(self, serializer):
        # 创建组织时，设置当前用户为管理员
        organization = serializer.save(admin=self.request.user)
        
        # 自动将创建者加入组织并设为管理员
        OrganizationMember.objects.create(
            organization=organization,
            user=self.request.user,
            role='admin'
        )
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def join(self, request, pk=None):
        """加入组织"""
        organization = self.get_object()
        
        # 检查是否已经是成员
        if OrganizationMember.objects.filter(user=request.user, organization=organization).exists():
            return Response({'error': '您已经是该组织的成员'}, status=status.HTTP_400_BAD_REQUEST)
        
        # 创建成员记录
        member = OrganizationMember.objects.create(
            user=request.user,
            organization=organization,
            role='member'
        )
        
        serializer = OrganizationMemberSerializer(member)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['delete'], permission_classes=[permissions.IsAuthenticated])
    def leave(self, request, pk=None):
        """离开组织"""
        organization = self.get_object()
        
        try:
            member = OrganizationMember.objects.get(user=request.user, organization=organization)
            
            # 管理员不能离开自己的组织
            if member.role == 'admin' and organization.admin == request.user:
                return Response({'error': '组织管理员不能离开组织'}, status=status.HTTP_400_BAD_REQUEST)
            
            member.delete()
            return Response({'message': '成功离开组织'}, status=status.HTTP_200_OK)
        except OrganizationMember.DoesNotExist:
            return Response({'error': '您不是该组织的成员'}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['get'])
    def members(self, request, pk=None):
        """获取组织成员"""
        organization = self.get_object()
        members = OrganizationMember.objects.filter(organization=organization)
        serializer = OrganizationMemberSerializer(members, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def my_organizations(self, request):
        """我的组织"""
        memberships = OrganizationMember.objects.filter(user=request.user)
        organizations = [membership.organization for membership in memberships]
        serializer = OrganizationListSerializer(organizations, many=True, context={'request': request})
        return Response(serializer.data)