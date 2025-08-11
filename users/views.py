from django.shortcuts import render

def login_view(request):
    """登录页面视图"""
    return render(request, 'users/login.html')

def register_view(request):
    """注册页面视图"""
    return render(request, 'users/register.html')