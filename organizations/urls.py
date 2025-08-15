from django.urls import path
from . import views

app_name = 'organizations'
urlpatterns = [
    path('', views.organization_list, name='organization_list'),       # 组织列表
    path('<int:org_id>/', views.organization_detail, name='organization_detail'), # 组织详情
    path('create/', views.create_organization, name='create_organization'), # 创建组织
    path('<int:org_id>/join/', views.join_organization, name='join_organization'), # 加入组织
    path('<int:org_id>/members/', views.organization_members, name='organization_members'), # 组织成员
    path('<int:org_id>/events/', views.organization_events, name='organization_events'), # 组织事件
    path('my-organizations/', views.my_organizations, name='my_organizations'), # 我的组织
]