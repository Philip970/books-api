from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError
from datetime import date
import re


def _clean_isbn(value: str) -> str:
    if value is None:
        return value
    return re.sub(r"[\s-]", "", value)


def validate_isbn(value: str):
    s = _clean_isbn(value)
    if not s:
        raise ValidationError("L'ISBN est requis.")

    if len(s) not in (10, 13):
        raise ValidationError("Longueur ISBN invalide: 10 ou 13 chiffres attendus.")

    if len(s) == 10:
        if not (s[:-1].isdigit() and (s[-1].isdigit() or s[-1] in "Xx")):
            raise ValidationError(
                "L'ISBN-10 doit contenir 9 chiffres et éventuellement 'X' en dernière position."
            )
        total = 0
        for i, ch in enumerate(s):
            weight = 10 - i
            digit = 10 if ch in "Xx" else int(ch)
            total += weight * digit
        if total % 11 != 0:
            raise ValidationError("ISBN-10 invalide (clé de contrôle incorrecte).")

    if len(s) == 13:
        if not s.isdigit():
            raise ValidationError("L'ISBN-13 doit contenir uniquement des chiffres.")
        total = 0
        for i, ch in enumerate(s[:-1]):
            total += (1 if i % 2 == 0 else 3) * int(ch)
        check = (10 - (total % 10)) % 10
        if check != int(s[-1]):
            raise ValidationError("ISBN-13 invalide (clé de contrôle incorrecte).")


class Book(models.Model):
    category = models.ForeignKey(
        "Category", on_delete=models.SET_NULL, null=True, related_name="books"
    )
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    published_date = models.DateField(validators=[MaxValueValidator(date.today)])
    isbn = models.CharField(
        unique=True,
        validators=[validate_isbn],
        error_messages={
            "unique": "Un livre avec cet ISBN existe déjà.",
        },
    )
    pages = models.PositiveIntegerField(validators=[MinValueValidator(1)])

    def __str__(self):
        return f"{self.title} ({self.author})"


class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.name}"


class Review(models.Model):
    book = models.ForeignKey("Book", on_delete=models.CASCADE, related_name="reviews")
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    text = models.TextField(null=True, blank=True)


""" 
SBN‑13: 978-0-306-40615-7 (ou 9780306406157)
ISBN‑13: 978-3-16-148410-0 (ou 9783161484100)
ISBN‑13: 978-0-13-110362-7 (ou 9780131103627)
ISBN‑13: 978-0-13-235088-4 (ou 9780132350884)
ISBN‑13: 978-1-86197-271-2 (ou 9781861972712)
ISBN‑10: 0-306-40615-2 (ou 0306406152)
ISBN‑10: 0-13-110362-8 (ou 0131103628)

Non utilisés:

ISBN‑10: 0-201-63361-2 (ou 0201633612)
ISBN‑10: 043942089X (avec ‘X’ comme clé, ou 043942089X)
 """
