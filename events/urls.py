from django.urls import path
from . import views

app_name = 'events'
urlpatterns = [
    path('', views.event_list, name='event_list'),                    # 事件列表
    path('<int:event_id>/', views.event_detail, name='event_detail'), # 事件详情
    path('<int:event_id>/register/', views.register_event, name='register_event'), # 事件报名
    path('create/', views.create_event, name='create_event'),         # 创建事件
    path('<int:event_id>/edit/', views.edit_event, name='edit_event'), # 编辑事件
    path('my-events/', views.my_events, name='my_events'),            # 我的事件
    path('bookmarks/', views.bookmarked_events, name='bookmarked_events'), # 收藏的事件
]