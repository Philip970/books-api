from datetime import date
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.viewsets import ModelViewSet
from rest_framework.generics import ListAPIView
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


class RecentBooksViewSet(ListAPIView):
    serializer_class = BookSerializer

    def get_queryset(self):
        year_min = int(self.request.query_params.get("year_min", "2010"))
        start = date(year_min, 1, 1)
        return (
            Book.objects.select_related("category")
            .filter(published_date__gte=start)
            .order_by("-published_date")
        )


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
