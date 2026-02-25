from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom User model for MindWell app.
    """

    email = models.EmailField(unique=True, verbose_name="Email")
    avatar = models.ImageField(
        upload_to="avatars/", blank=True, null=True, verbose_name="Avatar"
    )
    bio = models.TextField(blank=True, verbose_name="Bio")
    meditation_hours = models.FloatField(default=0, verbose_name="Meditatsiya soatlari")
    tests_completed = models.IntegerField(default=0, verbose_name="Tugatilgan testlar")
    journal_entries_count = models.IntegerField(
        default=0, verbose_name="Jurnal yozuvlari soni"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqt")

    REQUIRED_FIELDS = ["email"]

    class Meta:
        verbose_name = "Foydalanuvchi"
        verbose_name_plural = "Foydalanuvchilar"
        ordering = ["-created_at"]

    def __str__(self):
        return self.email
