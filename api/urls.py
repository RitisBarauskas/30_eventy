from django.urls import path, include
from rest_framework import routers

from api.views import CategoryViewSet, CityViewSet, TagViewSet, InviteViewSet

router = routers.DefaultRouter()
router.register('tags', TagViewSet, basename='tags')
router.register('city', CityViewSet, basename='city')
router.register('invite', InviteViewSet, basename='invite')
router.register('category', CategoryViewSet, basename='category')


urlpatterns = [
    path('', include(router.urls)),
]