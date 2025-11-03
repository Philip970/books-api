import re
from django.db.models import Avg
from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from rest_framework.validators import UniqueValidator
from .models import Book, Category, Review


class BookSerializer(ModelSerializer):
    class Meta:
        model = Book
        fields = [
            "id",
            "title",
            "author",
            "published_date",
            "isbn",
            "pages",
            "rating",
            "category",
        ]

    isbn = serializers.CharField(
        validators=[
            UniqueValidator(
                queryset=Book.objects.all(),
                message="Un livre avec cet ISBN existe déjà.",
            )
        ],
    )

    rating = serializers.SerializerMethodField(method_name="calculate_rating")

    def calculate_rating(self, book: Book):
        data = book.reviews.aggregate(avg=Avg("rating"))
        avg = data.get("avg")
        return round(avg, 2) if avg is not None else 0

    def validate_isbn(self, value: str) -> str:
        # Normalise: retirer espaces et tirets afin de stocker une forme canonique
        s = re.sub(r"[\s-]", "", value or "")
        if not s:
            raise serializers.ValidationError("L'ISBN est requis.")
        return s

    def validate_pages(self, value: int) -> int:
        if value < 10:
            raise serializers.ValidationError(
                "Le nombre de pages doit etre superieur a 10"
            )
        return value


class CategorySerializer(ModelSerializer):
    books = BookSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = [
            "id",
            "name",
            "books",
        ]


class ReviewSerializer(ModelSerializer):
    class Meta:
        model = Review
        fields = ["id", "rating", "text"]

    def create(self, validated_data):
        book_id = self.context["book_id"]
        return Review.objects.create(book_id=book_id, **validated_data)
