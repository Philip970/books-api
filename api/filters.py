from django_filters.rest_framework import FilterSet
from .models import Book


class BookFilter(FilterSet):
    class Meta:
        model = Book
        fields = {
            "category_id": ["exact"],
            "category__name": ["exact", "icontains"],
            "author": ["icontains"],
            "published_date": ["gt", "lt"],
            "pages": ["gt", "lt"],
        }
