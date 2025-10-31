from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from .pagination import DefaultPagination
from .models import Book, Category
from .filters import BookFilter
from .serializers import BookSerializer, CategorySerializer


class BookViewSet(ModelViewSet):
    queryset = Book.objects.select_related("category").all()
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ["title", "author"]
    filterset_class = BookFilter
    pagination_class = DefaultPagination
    ordering_fields = ["published_date", "pages"]
    ordering = ["-published_date"]
    serializer_class = BookSerializer


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
