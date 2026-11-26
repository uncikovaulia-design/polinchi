from rest_framework import viewsets, filters
from .models import Post, Tag, Comment
from .serializers import PostSerializer, TagSerializer, CommentSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated

from rest_framework import generics
from .models import Post, Tag, Comment, ContactMessage
from .serializers import PostSerializer, TagSerializer, CommentSerializer, ContactMessageSerializer
from rest_framework.permissions import AllowAny

from django.contrib.auth.models import User
from .serializers import RegisterSerializer

class PostViewSet(viewsets.ModelViewSet):
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'content']

    def get_queryset(self):
        # Берем все посты
        queryset = Post.objects.all().order_by('-created_at')
        # Проверяем, передал ли фронтенд параметр "tag" в ссылке (например: ?tag=серьги)
        tag_name = self.request.query_params.get('tag', None)
        
        if tag_name:
            # Если передал, фильтруем посты по названию тега
            queryset = queryset.filter(tags__name__iexact=tag_name)
            
        return queryset

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all().order_by('-created_at')
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

# Представление для приема сообщений (доступно всем)
class ContactCreateView(generics.CreateAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [AllowAny] # Разрешаем отправлять сообщения без авторизации

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer