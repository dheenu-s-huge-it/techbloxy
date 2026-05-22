from django.contrib.auth.models import User
from rest_framework import serializers
from .models import BlogPost, PostCategories


class RegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def create(self, validated_data):

        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"],
        )

        return user


class PostSerializer(serializers.ModelSerializer):

    post_category = serializers.PrimaryKeyRelatedField(
        queryset=PostCategories.objects.all(), required=False, allow_null=True
    )

    class Meta:
        model = BlogPost

        fields = [
            "data_uniq_id",
            "post_title",
            "post_slug",
            "post_body",
            "post_published",
            "post_created_at",
            "post_updated_at",
            "post_author",
            "post_category",
        ]
        read_only_fields = ["post_slug", "post_author"]


class PostCategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = PostCategories

        fields = [
            "data_uniq_id",
            "category_title",
            "category_created_at",
            "category_updated_at",
        ]
