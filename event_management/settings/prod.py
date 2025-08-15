# /volume1/docker/apps/event_web/event_management/settings/prod.py
from .base import *
import os

# 生产环境设置
DEBUG = False
ALLOWED_HOSTS = [
    'bluedges.net',
    'www.bluedges.net', 
    'localhost', 
    '10.0.0.19',
    '*.trycloudflare.com'  # Cloudflare tunnel临时域名
]

# 数据库配置
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME', 'campus_events_db'),
        'USER': os.environ.get('DB_USER', 'postgres'),
        'PASSWORD': os.environ.get('DB_PASSWORD', '12345'),
        'HOST': os.environ.get('DB_HOST', '10.0.0.33'),
        'PORT': os.environ.get('DB_PORT', '5432'),
        'OPTIONS': {
            'client_encoding': 'UTF8',
        },
    }
}

# 静态文件配置
STATIC_URL = '/static/'
STATIC_ROOT = '/app/staticfiles'
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
]

# 添加静态文件存储配置
# 移除或注释掉这行，使用默认的静态文件存储
# STATICFILES_STORAGE = 'django.contrib.staticfiles.storage.ManifestStaticFilesStorage'

# 或者使用WhiteNoise的压缩存储
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Cloudflare相关设置
USE_X_FORWARDED_HOST = True
USE_X_FORWARDED_PORT = True
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# 安全设置
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# CSRF设置（重要）
CSRF_TRUSTED_ORIGINS = [
    'https://bluedges.net',
    'https://www.bluedges.net',
]