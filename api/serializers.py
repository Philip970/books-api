import re
from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from rest_framework.validators import UniqueValidator
from .models import Book, Category


class BookSerializer(ModelSerializer):
    isbn = serializers.CharField(
        validators=[
            UniqueValidator(
                queryset=Book.objects.all(),
                message="Un livre avec cet ISBN existe déjà.",
            )
        ],
    )

    class Meta:
        model = Book
        fields = "__all__"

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
