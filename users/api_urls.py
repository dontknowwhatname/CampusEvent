from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, register_api, login_api

router = DefaultRouter()
router.register(r'users', UserViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('auth/register/', register_api, name='register_api'),
    path('auth/login/', login_api, name='login_api'),
]