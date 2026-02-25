from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

app_name = "api"

router = DefaultRouter()
router.register(r"journals", views.JournalViewSet, basename="journal")
router.register(r"meditations", views.MeditationViewSet, basename="meditation")
router.register(
    r"meditation-sessions",
    views.MeditationSessionViewSet,
    basename="meditation-session",
)
router.register(r"psych-tests", views.PsychTestViewSet, basename="psych-test")
router.register(r"test-results", views.TestResultViewSet, basename="test-result")
router.register(r"badges", views.BadgeViewSet, basename="badge")
router.register(r"user-badges", views.UserBadgeViewSet, basename="user-badge")
router.register(r"settings", views.UserSettingsViewSet, basename="user-settings")

urlpatterns = [
    path("", include(router.urls)),
    path("statistics/", views.StatisticsView.as_view(), name="statistics"),
]
