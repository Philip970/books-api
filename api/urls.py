from rest_framework_nested import routers
from django.urls import path
from .views import BookViewSet, CategoryViewSet, RecentBooksViewSet

router = routers.DefaultRouter()
router.register("books", BookViewSet)
router.register("categories", CategoryViewSet)

category_router = routers.NestedSimpleRouter(router, "categories", lookup="category")
category_router.register("books", BookViewSet, basename="category-books")

urlpatterns = [
    path("books/recent/", RecentBooksViewSet.as_view(), name="books-recent"),
]
urlpatterns += router.urls + category_router.urls
