from django.contrib import admin
from .models import (
    Journal,
    Meditation,
    MeditationSession,
    PsychTest,
    TestQuestion,
    TestOption,
    TestResult,
    Badge,
    UserBadge,
    UserSettings,
)


@admin.register(Journal)
class JournalAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "title", "mood", "mood_rating", "created_at"]
    list_filter = ["mood", "created_at"]
    search_fields = ["title", "content", "user__email"]
    raw_id_fields = ["user"]


@admin.register(Meditation)
class MeditationAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "title",
        "category",
        "duration",
        "difficulty",
        "rating",
        "is_featured",
    ]
    list_filter = ["category", "difficulty", "is_featured"]
    search_fields = ["title", "description"]


@admin.register(MeditationSession)
class MeditationSessionAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "meditation", "duration_completed", "completed_at"]
    list_filter = ["completed_at"]
    raw_id_fields = ["user", "meditation"]


@admin.register(PsychTest)
class PsychTestAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "title",
        "category",
        "duration",
        "question_count",
        "rating",
        "is_featured",
    ]
    list_filter = ["category", "is_featured"]
    search_fields = ["title", "description"]


class TestOptionInline(admin.TabularInline):
    model = TestOption
    extra = 1


@admin.register(TestQuestion)
class TestQuestionAdmin(admin.ModelAdmin):
    list_display = ["id", "test", "text", "order"]
    list_filter = ["test"]
    inlines = [TestOptionInline]
    raw_id_fields = ["test"]


@admin.register(TestResult)
class TestResultAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "test", "percentage", "completed_at"]
    list_filter = ["completed_at", "test"]
    raw_id_fields = ["user", "test"]


@admin.register(Badge)
class BadgeAdmin(admin.ModelAdmin):
    list_display = ["id", "icon", "title", "requirement_type", "requirement_value"]
    list_filter = ["requirement_type"]
    search_fields = ["title"]


@admin.register(UserBadge)
class UserBadgeAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "badge", "earned_at"]
    raw_id_fields = ["user", "badge"]


@admin.register(UserSettings)
class UserSettingsAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "user",
        "notifications_enabled",
        "sound_enabled",
        "dark_mode_enabled",
    ]
    raw_id_fields = ["user"]
