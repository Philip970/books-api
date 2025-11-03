from rest_framework_nested import routers
from django.urls import path
from .views import BookViewSet, CategoryViewSet, RecentBooksViewSet, ReviewViewSet

router = routers.DefaultRouter()
router.register("books", BookViewSet, basename="books")
router.register("categories", CategoryViewSet)

category_router = routers.NestedSimpleRouter(router, "categories", lookup="category")
category_router.register("books", BookViewSet, basename="category-books")

book_router = routers.NestedSimpleRouter(router, "books", lookup="book")
book_router.register("reviews", ReviewViewSet, basename="book-reviews")

urlpatterns = [
    path("books/recent/", RecentBooksViewSet.as_view(), name="books-recent"),
]
urlpatterns += router.urls + category_router.urls + book_router.urls
