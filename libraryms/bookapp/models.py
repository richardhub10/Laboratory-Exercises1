
from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

class BookRecord(models.Model):
    title = models.CharField(max_length=200, help_text="The title of the book.")
    author = models.CharField(max_length=100, help_text="The author of the book.")
    isbn = models.CharField(max_length=13, unique=True, help_text="The 13-digit ISBN.")
    published_date = models.DateField(help_text="The date the book was published.")
    genre = models.CharField(max_length=50, help_text="The genre of the book.")
    date_added = models.DateTimeField(auto_now_add=True, help_text="The date and time the record was added.")

    def clean(self):
       
        pass

    def __str__(self):
        return f"{self.title} by {self.author}"