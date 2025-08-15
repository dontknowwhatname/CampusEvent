from django.urls import path
from . import views

app_name = 'users'
urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),               # logout
    path('profile/', views.profile_view, name='profile'),            # profile
    path('profile/edit/', views.edit_profile, name='edit_profile'),  # edit profile
    path('dashboard/', views.dashboard, name='dashboard'),           # dashboard
    path('settings/', views.user_settings, name='user_settings'),   # user settings
]