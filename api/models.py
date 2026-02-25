from django.db import models
from django.conf import settings


class Journal(models.Model):
    """
    Jurnal yozuvlari modeli
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="journals"
    )
    title = models.CharField(max_length=200, verbose_name="Sarlavha")
    content = models.TextField(verbose_name="Yozuv")
    mood = models.CharField(max_length=10, verbose_name="Kayfiyat")
    mood_rating = models.IntegerField(default=3, verbose_name="Kayfiyat reytingi")
    sleep_hours = models.FloatField(default=0, verbose_name="Uyqu soatlari")
    exercise_minutes = models.IntegerField(default=0, verbose_name="Sport daqiqalari")
    water_glasses = models.IntegerField(default=0, verbose_name="Suv stakanlari")
    tags = models.JSONField(default=list, verbose_name="Teglar")
    stress_factors = models.JSONField(default=list, verbose_name="Stress omillari")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqt")

    class Meta:
        verbose_name = "Jurnal"
        verbose_name_plural = "Jurnallar"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} - {self.user.email}"


class Meditation(models.Model):
    """
    Meditatsiya modeli
    """

    title = models.CharField(max_length=200, verbose_name="Sarlavha")
    description = models.TextField(verbose_name="Tavsif")
    duration = models.IntegerField(verbose_name="Davomiylik (daqiqa)")
    difficulty = models.CharField(
        max_length=50,
        choices=[
            ("Boshlang'ich", "Boshlang'ich"),
            ("O'rta", "O'rta"),
            ("Yuqori", "Yuqori"),
        ],
        verbose_name="Qiyinlik",
    )
    rating = models.FloatField(default=0, verbose_name="Reyting")
    users_count = models.IntegerField(default=0, verbose_name="Foydalanuvchilar soni")
    color1 = models.CharField(
        max_length=20, default="0xFF9C27B0", verbose_name="Rang 1"
    )
    color2 = models.CharField(
        max_length=20, default="0xFF7B68EE", verbose_name="Rang 2"
    )
    icon = models.CharField(max_length=10, default="🧘", verbose_name="Ikona")
    category = models.CharField(
        max_length=50,
        choices=[
            ("Nafas", "Nafas"),
            ("Tinchlik", "Tinchlik"),
            ("Uyqu", "Uyqu"),
            ("Stress", "Stress"),
            ("Diqqat", "Diqqat"),
            ("Energiya", "Energiya"),
        ],
        verbose_name="Kategoriya",
    )
    audio_url = models.URLField(blank=True, verbose_name="Audio URL")
    is_featured = models.BooleanField(default=False, verbose_name="Ta'kidlangan")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Meditatsiya"
        verbose_name_plural = "Meditatsiyalar"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class MeditationSession(models.Model):
    """
    Meditatsiya sessiyalari
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="meditation_sessions",
    )
    meditation = models.ForeignKey(
        Meditation, on_delete=models.CASCADE, related_name="sessions"
    )
    duration_completed = models.IntegerField(verbose_name="Davomiylik (daqiqa)")
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Meditatsiya sessiyasi"
        verbose_name_plural = "Meditatsiya sessiyalari"
        ordering = ["-completed_at"]

    def __str__(self):
        return f"{self.user.email} - {self.meditation.title}"


class PsychTest(models.Model):
    """
    Psixologik testlar modeli
    """

    title = models.CharField(max_length=200, verbose_name="Sarlavha")
    description = models.TextField(verbose_name="Tavsif")
    category = models.CharField(
        max_length=50,
        choices=[
            ("Stress", "Stress"),
            ("Tashvish", "Tashvish"),
            ("Depressiya", "Depressiya"),
            ("Shaxsiyat", "Shaxsiyat"),
            ("IQ", "IQ"),
        ],
        verbose_name="Kategoriya",
    )
    duration = models.IntegerField(verbose_name="Davomiylik (daqiqa)")
    question_count = models.IntegerField(verbose_name="Savollar soni")
    rating = models.FloatField(default=0, verbose_name="Reyting")
    color1 = models.CharField(
        max_length=20, default="0xFF5B9BD5", verbose_name="Rang 1"
    )
    color2 = models.CharField(
        max_length=20, default="0xFF4A90E2", verbose_name="Rang 2"
    )
    icon = models.CharField(max_length=10, default="🧠", verbose_name="Ikona")
    is_featured = models.BooleanField(default=False, verbose_name="Ta'kidlangan")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Psixologik test"
        verbose_name_plural = "Psixologik testlar"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class TestQuestion(models.Model):
    """
    Test savollari
    """

    test = models.ForeignKey(
        PsychTest, on_delete=models.CASCADE, related_name="questions"
    )
    text = models.TextField(verbose_name="Savol matni")
    order = models.IntegerField(default=0, verbose_name="Tartib")

    class Meta:
        verbose_name = "Test savoli"
        verbose_name_plural = "Test savollari"
        ordering = ["order"]

    def __str__(self):
        return self.text[:50]


class TestOption(models.Model):
    """
    Test variantlari
    """

    question = models.ForeignKey(
        TestQuestion, on_delete=models.CASCADE, related_name="options"
    )
    label = models.CharField(max_length=200, verbose_name="Variant matni")
    value = models.IntegerField(default=0, verbose_name="Ball")

    class Meta:
        verbose_name = "Test variant"
        verbose_name_plural = "Test variantlari"

    def __str__(self):
        return self.label


class TestResult(models.Model):
    """
    Test natijalari
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="test_results"
    )
    test = models.ForeignKey(
        PsychTest, on_delete=models.CASCADE, related_name="results"
    )
    percentage = models.IntegerField(verbose_name="Natija foizda")
    result_emoji = models.CharField(max_length=10, verbose_name="Natija emoji")
    answers = models.JSONField(verbose_name="Javoblar")
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Test natijasi"
        verbose_name_plural = "Test natijalari"
        ordering = ["-completed_at"]

    def __str__(self):
        return f"{self.user.email} - {self.test.title} - {self.percentage}%"


class Badge(models.Model):
    """
    Yutuqlar (badges)
    """

    icon = models.CharField(max_length=10, verbose_name="Ikona")
    title = models.CharField(max_length=100, verbose_name="Nomi")
    description = models.TextField(verbose_name="Tavsif")
    requirement_type = models.CharField(
        max_length=50,
        choices=[
            ("meditation_streak", "Meditatsiya ketma-ketligi"),
            ("meditation_count", "Meditatsiya soni"),
            ("journal_count", "Jurnal soni"),
            ("test_count", "Test soni"),
        ],
        verbose_name="Talab turi",
    )
    requirement_value = models.IntegerField(verbose_name="Talab qiymati")

    class Meta:
        verbose_name = "Yutuq"
        verbose_name_plural = "Yutuqlar"

    def __str__(self):
        return self.title


class UserBadge(models.Model):
    """
    Foydalanuvchi yutuqlari
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="badges"
    )
    badge = models.ForeignKey(Badge, on_delete=models.CASCADE, related_name="users")
    earned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Foydalanuvchi yutug'i"
        verbose_name_plural = "Foydalanuvchi yutuqlari"

    def __str__(self):
        return f"{self.user.email} - {self.badge.title}"


class UserSettings(models.Model):
    """
    Foydalanuvchi sozlamalari
    """

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="settings"
    )
    notifications_enabled = models.BooleanField(
        default=True, verbose_name="Bildirishnomalar"
    )
    sound_enabled = models.BooleanField(default=True, verbose_name="Ovozlar")
    vibration_enabled = models.BooleanField(default=True, verbose_name="Vibratsiya")
    dark_mode_enabled = models.BooleanField(
        default=False, verbose_name="Qorong'u rejim"
    )
    daily_reminder_time = models.TimeField(
        null=True, blank=True, verbose_name="Kunlik eslatma vaqti"
    )

    class Meta:
        verbose_name = "Foydalanuvchi sozlamasi"
        verbose_name_plural = "Foydalanuvchi sozlamalari"

    def __str__(self):
        return f"Sozlamalar - {self.user.email}"
