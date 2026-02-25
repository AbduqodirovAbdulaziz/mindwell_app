from rest_framework import viewsets, generics
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.db.models import Avg
from .models import (
    Journal,
    Meditation,
    MeditationSession,
    PsychTest,
    TestResult,
    Badge,
    UserBadge,
    UserSettings,
)
from .serializers import (
    JournalSerializer,
    MeditationSerializer,
    MeditationSessionSerializer,
    PsychTestSerializer,
    TestResultSerializer,
    BadgeSerializer,
    UserBadgeSerializer,
    UserSettingsSerializer,
)


class JournalViewSet(viewsets.ModelViewSet):
    """Jurnal CRUD API"""

    serializer_class = JournalSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Journal.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class MeditationViewSet(viewsets.ReadOnlyModelViewSet):
    """Meditatsiyalarni ko'rish API (faqat o'qish)"""

    serializer_class = MeditationSerializer
    permission_classes = [AllowAny]
    queryset = Meditation.objects.all()

    def get_queryset(self):
        queryset = super().get_queryset()
        category = self.request.query_params.get("category")
        if category and category != "Hammasi":
            queryset = queryset.filter(category=category)
        return queryset

    @action(detail=True, methods=["post"])
    def start(self, request, pk=None):
        """Meditatsiyani boshlash"""
        meditation = self.get_object()
        duration = int(request.data.get("duration", meditation.duration))

        session = MeditationSession.objects.create(
            user=request.user, meditation=meditation, duration_completed=duration
        )

        user = request.user
        user.meditation_hours += duration / 60
        user.save()

        return Response(
            {
                "message": "Meditatsiya muvaffaqiyatli yakunlandi",
                "session": MeditationSessionSerializer(session).data,
            }
        )


class MeditationSessionViewSet(viewsets.ModelViewSet):
    """Meditatsiya sessiyalari API"""

    serializer_class = MeditationSessionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return MeditationSession.objects.filter(user=self.request.user)


class PsychTestViewSet(viewsets.ReadOnlyModelViewSet):
    """Psixologik testlarni ko'rish API"""

    serializer_class = PsychTestSerializer
    permission_classes = [AllowAny]
    queryset = PsychTest.objects.all()

    def get_queryset(self):
        queryset = super().get_queryset()
        category = self.request.query_params.get("category")
        if category and category != "Hammasi":
            queryset = queryset.filter(category=category)
        return queryset


class TestResultViewSet(viewsets.ModelViewSet):
    """Test natijalari API"""

    serializer_class = TestResultSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return TestResult.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        result = serializer.save()

        user = self.request.user
        user.tests_completed += 1
        user.save()

        self.check_and_award_badges(user)

        return result

    def check_and_award_badges(self, user):
        """Foydalanuvchi uchun yutuqlarni tekshirish"""
        test_count = user.tests_completed
        meditation_count = user.meditation_sessions.count()

        badges_to_award = Badge.objects.filter(
            requirement_type="test_count", requirement_value__lte=test_count
        ).exclude(userbadge__user=user)

        for badge in badges_to_award:
            UserBadge.objects.create(user=user, badge=badge)


class BadgeViewSet(viewsets.ReadOnlyModelViewSet):
    """Yutuqlarni ko'rish API"""

    serializer_class = BadgeSerializer
    permission_classes = [AllowAny]
    queryset = Badge.objects.all()


class UserBadgeViewSet(viewsets.ReadOnlyModelViewSet):
    """Foydalanuvchi yutuqlarini ko'rish API"""

    serializer_class = UserBadgeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserBadge.objects.filter(user=self.request.user)


class UserSettingsViewSet(viewsets.ModelViewSet):
    """Foydalanuvchi sozlamalari API"""

    serializer_class = UserSettingsSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserSettings.objects.filter(user=self.request.user)

    def get_object(self):
        obj, created = UserSettings.objects.get_or_create(user=self.request.user)
        return obj

    def list(self, request, *args, **kwargs):
        obj = self.get_object()
        serializer = self.get_serializer(obj)
        return Response(serializer.data)


class StatisticsView(generics.GenericAPIView):
    """Foydalanuvchi statistikasi API"""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        journal_count = Journal.objects.filter(user=user).count()
        avg_mood = Journal.objects.filter(user=user).aggregate(Avg("mood_rating"))

        meditation_sessions = MeditationSession.objects.filter(user=user)
        total_meditation_minutes = sum(
            s.duration_completed for s in meditation_sessions
        )

        test_results = TestResult.objects.filter(user=user)
        latest_stress = test_results.first().percentage if test_results.exists() else 0

        return Response(
            {
                "journal_count": journal_count,
                "average_mood": avg_mood.get("mood_rating__avg", 0) or 0,
                "meditation_hours": round(user.meditation_hours, 1),
                "total_meditation_minutes": total_meditation_minutes,
                "tests_completed": user.tests_completed,
                "latest_stress": latest_stress,
            }
        )
