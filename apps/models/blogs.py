from django.db.models import Model, ForeignKey, CASCADE, ManyToManyField
from django.db.models.fields import CharField, SlugField, TextField, IntegerField, DateTimeField


class Category(Model):
    name = CharField(max_length=100, unique=True)
    slug = SlugField(max_length=100)

    def __str__(self):
        return self.name


class Tag(Model):
    name = CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Post(Model):
    title = CharField(max_length=100)
    content = TextField()
    views_count = IntegerField(default=0)
    author = ForeignKey("apps.User", CASCADE, related_name="posts")
    category = ForeignKey("apps.Category", on_delete=CASCADE, related_name="posts")
    tags = ManyToManyField("apps.Tag", related_name="posts")
    created_at = DateTimeField(auto_now_add=True)


class Like(Model):
    post = ForeignKey("apps.Post", on_delete=CASCADE, related_name="likes")
    user = ForeignKey("apps.User", on_delete=CASCADE, related_name="likes")

    class Meta:
        unique_together = (("post", "user"),)
