from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EventViewSet, LocationViewSet

router = DefaultRouter()
router.register(r'events', EventViewSet)
router.register(r'locations', LocationViewSet)

urlpatterns = [
    path('', include(router.urls)),
]