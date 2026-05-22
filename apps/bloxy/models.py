import uuid
from django.db import models
from django.utils.text import slugify
from django.urls import reverse
from django.contrib.auth.models import User


def generate_uuid():
    return uuid.uuid4().hex


# DELETE FROM django_migrations WHERE app = 'techbloxy';


class PostCategories(models.Model):
    data_uniq_id = models.CharField(
        default=generate_uuid, primary_key=True, editable=False, max_length=40
    )
    category_slug = models.SlugField(null=True, blank=True, unique=True)
    category_title = models.CharField(max_length=50)
    category_created_at = models.DateTimeField(auto_now_add=True)
    category_updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        new_base_slug = (
            slugify(self.category_title) if self.category_title else "category"
        )

        if not self.category_slug or not self.category_slug.startswith(new_base_slug):
            slug = new_base_slug

            while (
                PostCategories.objects.filter(category_slug=slug)
                .exclude(id=self.id)
                .exists()
            ):
                slug = f"{new_base_slug}-{uuid.uuid4().hex[:6]}"

            self.category_slug = slug

        super().save(*args, **kwargs)

    def __str__(self):
        return self.category_title

    class Meta:
        ordering = ["-category_created_at"]
        verbose_name_plural = "Post Categories"


class BlogPost(models.Model):
    data_uniq_id = models.CharField(
        default=generate_uuid, primary_key=True, editable=False, max_length=40
    )
    post_title = models.CharField(max_length=200)
    post_slug = models.SlugField(null=True, blank=True, unique=True)
    post_body = models.TextField()
    post_published = models.BooleanField(default=False)
    post_created_at = models.DateTimeField(auto_now_add=True)
    post_updated_at = models.DateTimeField(auto_now=True)
    post_category = models.ForeignKey(
        PostCategories, on_delete=models.CASCADE, null=True, blank=True
    )
    post_author = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="posts", null=True, blank=True
    )

    def save(self, *args, **kwargs):
        new_base_slug = (
            slugify(self.category_title) if self.category_title else "category"
        )

        if not self.category_slug or not self.category_slug.startswith(new_base_slug):
            slug = new_base_slug

            while (
                PostCategories.objects.filter(category_slug=slug)
                .exclude(id=self.id)
                .exists()
            ):
                slug = f"{new_base_slug}-{uuid.uuid4().hex[:6]}"

            self.category_slug = slug

        super().save(*args, **kwargs)

    def __str__(self):
        return self.post_title

    class Meta:
        indexes = [
            models.Index(fields=["post_created_at"]),
            models.Index(fields=["post_published", "-post_created_at"]),
        ]

        ordering = ["-post_created_at"]

        verbose_name_plural = "Blog Posts"


class PostDetails(models.Model):
    data_uniq_id = models.CharField(
        default=generate_uuid, primary_key=True, editable=False, max_length=40
    )
    post_title = models.CharField(max_length=200)
    post_body = models.TextField()
    post_published = models.BooleanField(default=False)
    post_created_at = models.DateTimeField(auto_now_add=True)
    post_updated_at = models.DateTimeField(auto_now=True)
    post = models.ForeignKey(BlogPost, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.post_title

    class Meta:
        ordering = ["-post_created_at"]
        verbose_name_plural = "Post Details"

    def get_absolute_url(self):
        return reverse("app:post_details", kwargs={"slug": self.post_slug})


class PostComments(models.Model):
    data_uniq_id = models.CharField(
        default=generate_uuid, primary_key=True, editable=False, max_length=40
    )
    post_title = models.CharField(max_length=200)
    post_description = models.TextField(max_length=10000, null=True, blank=True)
    post_created_at = models.DateTimeField(auto_now_add=True)
    post_updated_at = models.DateTimeField(auto_now=True)
    post = models.ForeignKey(BlogPost, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.post_title

    class Meta:
        ordering = ["-post_created_at"]
        verbose_name_plural = "Post Comments"
