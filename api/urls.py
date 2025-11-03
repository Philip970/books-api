from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import BookViewSet, CategoryViewSet, RecentBooksViewSet

router = DefaultRouter()
router.register("books", BookViewSet)
router.register("categories", CategoryViewSet)

# Place the custom route BEFORE router URLs so it doesn't get captured by
# the router's "books/<pk>/" pattern (which would treat "recent" as a pk).
urlpatterns = [
    path("books/recent/", RecentBooksViewSet.as_view(), name="books-recent"),
]
urlpatterns += router.urls
