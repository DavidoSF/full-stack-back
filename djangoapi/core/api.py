import logging
from rest_framework import viewsets, permissions
from rest_framework.pagination import PageNumberPagination
from .models import BookModel, ProductModel
from .serializers import BookModelSerializer, ProductModelSerializer
from logging import getLogger

logging.basicConfig(level=logging.INFO)
logger = getLogger(__name__)

class ProductPagination(PageNumberPagination):
    page_size = 10

class ProductModelViewSet(viewsets.ModelViewSet):
    queryset = ProductModel.objects.order_by("-id")
    serializer_class = ProductModelSerializer
    permission_classes = [permissions.AllowAny]
    # pagination_class = ProductPagination # Overrided in settings.py

    def perform_create(self, serializer):
        product: ProductModel = serializer.save()
        logger.info(f"Product created: {product.name} (ID: {product.id})")
        return super().perform_create(serializer)

class BookPagination(PageNumberPagination):
    page_size = 5

class BookModelViewSet(viewsets.ModelViewSet):
    queryset = BookModel.objects.order_by("-id")
    serializer_class = BookModelSerializer
    permission_classes = [permissions.AllowAny]
    # pagination_class = BookPagination # Overrided in settings.py

    def perform_create(self, serializer):
        book: BookModel = serializer.save()
        logger.info(f"Book created: {book.title} (ID: {book.id})")
        return super().perform_create(serializer)