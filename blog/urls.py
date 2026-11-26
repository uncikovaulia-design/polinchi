from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, CommentViewSet, TagViewSet

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, CommentViewSet, TagViewSet, ContactCreateView

from .views import PostViewSet, CommentViewSet, TagViewSet, ContactCreateView, RegisterView

router = DefaultRouter()
router.register(r'posts', PostViewSet, basename='post')
router.register(r'comments', CommentViewSet, basename='comment')
router.register(r'tags', TagViewSet, basename='tag')

urlpatterns = [
    path('', include(router.urls)),
    path('contact/', ContactCreateView.as_view(), name='contact'),
]

urlpatterns = [
    path('', include(router.urls)),
    path('contact/', ContactCreateView.as_view(), name='contact'),
    path('register/', RegisterView.as_view(), name='register'), # <-- НОВЫЙ ПУТЬ
]