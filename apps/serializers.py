from rest_framework.fields import SerializerMethodField, HiddenField, CurrentUserDefault, CharField
from rest_framework.serializers import ModelSerializer, ListSerializer

from apps.models import Post, Tag


class PostListSerializer(
    ModelSerializer):  # Bu serializer class ni  (is_liked)  methodida post qilayotganda conflict chiqmasligi uchun yaratdim
    likes_count = SerializerMethodField()
    is_liked = SerializerMethodField()
    author = HiddenField(
        default=CurrentUserDefault())

    class Meta:
        model = Post
        fields = 'title', 'content', 'views_count', 'author', 'category', 'is_liked'

    def get_is_liked(self, obj: Post):
        return obj.is_liked

    def get_likes_count(self, obj: Post):
        return obj.likes_count


class PostCreateModelSerializer(ModelSerializer):
    likes_count = SerializerMethodField()
    is_liked = SerializerMethodField()
    author = HiddenField(default=CurrentUserDefault())
    tags = ListSerializer(child=CharField(), write_only=True)

    class Meta:
        model = Post
        fields = 'title', 'content', 'views_count', 'author', 'category', 'tags', 'is_liked'
        read_only_fields = 'views_count', 'author',

    def create(self, validated_data):
        tags = validated_data.pop('tags')

        post = Post.objects.create(**validated_data)
        for tag_name in tags:
            tag, created = Tag.objects.get_or_create(name=tag_name)
            post.tags.add(tag)

        return post

    def update(self, instance, validated_data):
        tags_data = validated_data.pop('tags', None)

        instance = super().update(instance, validated_data)

        if tags_data is not None:
            tags = []
            for tag_name in tags_data:
                tag, _ = Tag.objects.get_or_create(name=tag_name)
                tags.append(tag)

            instance.tags.set(tags)
