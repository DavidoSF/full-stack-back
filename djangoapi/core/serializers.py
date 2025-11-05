from rest_framework import serializers
from .models import BookModel, ProductModel


class ProductModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductModel
        fields = ["id", "name", "price", "created_at"]
        read_only_fields = ["id", "created_at"]


class BookModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookModel
        fields = ["id", "title", "author", "published_date"]
        read_only_fields = ["id"]
