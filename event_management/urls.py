from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Web页面路由
    path('', include('events.urls')),
    path('users/', include('users.urls')),
    path('organizations/', include('organizations.urls')),
    
    # API路由
    path('api/', include('events.api_urls')),
    path('api/', include('users.api_urls')),
    path('api/', include('organizations.api_urls')),
    
    # JWT认证
    path('api/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

# Serve static files in development environment
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
