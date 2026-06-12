from rest_framework import serializers
from .models import Book


class BookSerializer(serializers.ModelSerializer):
    """
    Converts Book model instances to/from JSON.
    Also validates all incoming data before saving.
    """

    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'rating', 'is_featured']

    # --- Custom Validation ---

    def validate_title(self, value):
        if not value.strip():
            raise serializers.ValidationError("Title cannot be blank.")
        return value.strip()

    def validate_author(self, value):
        if not value.strip():
            raise serializers.ValidationError("Author cannot be blank.")
        return value.strip()

    def validate_rating(self, value):
        if value < 0.0 or value > 5.0:
            raise serializers.ValidationError(
                "Rating must be between 0.0 and 5.0."
            )
        return value
