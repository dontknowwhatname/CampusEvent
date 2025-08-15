# /volume1/docker/apps/event_web/Dockerfile
FROM python:3.10-slim

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 设置工作目录
WORKDIR /app

# 复制依赖文件
COPY requirements.txt .

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt gunicorn whitenoise

# 复制项目代码
COPY . .

# 创建静态文件目录并设置权限
RUN mkdir -p /app/staticfiles && chmod 755 /app/staticfiles

# 设置环境变量
ENV DJANGO_SETTINGS_MODULE=event_management.settings.prod
ENV PYTHONPATH=/app

# 收集静态文件
RUN python manage.py collectstatic --noinput --clear

# 暴露端口
EXPOSE 8000

# 启动命令
CMD ["gunicorn", "event_management.wsgi:application", "--bind", "0.0.0.0:8000"]