from rest_framework import serializers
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


class JournalSerializer(serializers.ModelSerializer):
    """
    Jurnal serializeri
    """

    class Meta:
        model = Journal
        fields = [
            "id",
            "title",
            "content",
            "mood",
            "mood_rating",
            "sleep_hours",
            "exercise_minutes",
            "water_glasses",
            "tags",
            "stress_factors",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)


class MeditationSerializer(serializers.ModelSerializer):
    """
    Meditatsiya serializeri
    """

    class Meta:
        model = Meditation
        fields = [
            "id",
            "title",
            "description",
            "duration",
            "difficulty",
            "rating",
            "users_count",
            "color1",
            "color2",
            "icon",
            "category",
            "audio_url",
            "is_featured",
            "created_at",
        ]
        read_only_fields = ["id", "rating", "users_count", "created_at"]


class MeditationSessionSerializer(serializers.ModelSerializer):
    """
    Meditatsiya sessiyasi serializeri
    """

    meditation_title = serializers.CharField(source="meditation.title", read_only=True)

    class Meta:
        model = MeditationSession
        fields = [
            "id",
            "meditation",
            "meditation_title",
            "duration_completed",
            "completed_at",
        ]
        read_only_fields = ["id", "completed_at"]

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)


class TestOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TestOption
        fields = ["id", "label", "value"]


class TestQuestionSerializer(serializers.ModelSerializer):
    options = TestOptionSerializer(many=True, read_only=True)

    class Meta:
        model = TestQuestion
        fields = ["id", "text", "order", "options"]


class PsychTestSerializer(serializers.ModelSerializer):
    questions = TestQuestionSerializer(many=True, read_only=True)

    class Meta:
        model = PsychTest
        fields = [
            "id",
            "title",
            "description",
            "category",
            "duration",
            "question_count",
            "rating",
            "color1",
            "color2",
            "icon",
            "is_featured",
            "questions",
            "created_at",
        ]
        read_only_fields = ["id", "rating", "created_at"]


class TestResultSerializer(serializers.ModelSerializer):
    test_title = serializers.CharField(source="test.title", read_only=True)

    class Meta:
        model = TestResult
        fields = [
            "id",
            "test",
            "test_title",
            "percentage",
            "result_emoji",
            "answers",
            "completed_at",
        ]
        read_only_fields = ["id", "completed_at"]

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)


class BadgeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Badge
        fields = [
            "id",
            "icon",
            "title",
            "description",
            "requirement_type",
            "requirement_value",
        ]


class UserBadgeSerializer(serializers.ModelSerializer):
    badge = BadgeSerializer(read_only=True)

    class Meta:
        model = UserBadge
        fields = ["id", "badge", "earned_at"]


class UserSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserSettings
        fields = [
            "id",
            "notifications_enabled",
            "sound_enabled",
            "vibration_enabled",
            "dark_mode_enabled",
            "daily_reminder_time",
        ]
        read_only_fields = ["id"]

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)
