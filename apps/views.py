from django.db.models import Exists, OuterRef, Value, BooleanField
from django.db.models.aggregates import Count
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.decorators import action
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from apps.filters import PostFilter
from apps.models import Post, Like
from apps.permissions import IsAuthorOrAdminOrReadOnly
from apps.serializers import PostCreateModelSerializer, PostListSerializer


class PostViewSet(ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostCreateModelSerializer
    filter_backends = (DjangoFilterBackend, SearchFilter, OrderingFilter)
    filterset_class = PostFilter
    ordering_fields = 'created_at', 'views_count',
    search_fields = 'title', 'content'
    permission_classes = [IsAuthenticated, IsAuthorOrAdminOrReadOnly]

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        Like.objects.get_or_create(post=pk, user=request.user)
        return Response({'status': 'success'})

    @action(detail=True, methods=['post'])
    def unliked(self, request, pk=None):
        Like.objects.filter(post=pk, user=request.user).delete()
        return Response({'status': 'success'})

    @action(detail=False, methods=['get'])
    def my_posts(self, request, pk=None):
        posts = Post.objects.filter(user=request.user, post=pk)
        serializer = self.get_serializer(posts, many=True)
        return Response(serializer.data)

    def get_serializer_class(self):
        if self.request.method in ['GET']:
            return PostListSerializer
        return PostCreateModelSerializer

    def get_queryset(self):
        qs = super().get_queryset().select_related(
            'author', 'category'
        ).prefetch_related(
            'tags', 'likes'
        )
        user = self.request.user

        qs.select_related('category', 'author').prefetch_related('tags')

        if user.is_authenticated:
            key = Exists(Like.objects.filter(post_id=OuterRef('pk'), user=user))
        else:
            key = Value(False, BooleanField())
        return qs.annotate(likes_count=Count('likes'), is_liked=key)
