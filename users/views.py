from rest_framework import status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate, get_user_model
from .serializers import UserSerializer, LoginSerializer, RegisterSerializer

User = get_user_model()


class RegisterView(generics.CreateAPIView):
    """
    Ro'yxatdan o'tish uchun API
    """

    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        return Response(
            {
                "user": UserSerializer(user).data,
                "token": token.key,
                "message": "Muvaffaqiyatli ro'yxatdan o'tdingiz",
            },
            status=status.HTTP_201_CREATED,
        )


class LoginView(APIView):
    """
    Tizimga kirish uchun API
    """

    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = authenticate(
            username=serializer.validated_data["email"],
            password=serializer.validated_data["password"],
        )

        if user:
            token, created = Token.objects.get_or_create(user=user)
            return Response(
                {
                    "user": UserSerializer(user).data,
                    "token": token.key,
                    "message": "Muvaffaqiyatli kirish",
                }
            )

        return Response(
            {"error": "Email yoki parol noto'g'ri"}, status=status.HTTP_400_BAD_REQUEST
        )


class LogoutView(APIView):
    """
    Tizimdan chiqish uchun API
    """

    permission_classes = [IsAuthenticated]

    def post(self, request):
        request.user.auth_token.delete()
        return Response({"message": "Muvaffaqiyatli chiqdingiz"})


class ProfileView(generics.RetrieveUpdateAPIView):
    """
    Foydalanuvchi profilini ko'rish va tahrirlash
    """

    permission_classes = [IsAuthenticated]
    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user


class ChangePasswordView(APIView):
    """
    Parolni o'zgartirish
    """

    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        old_password = request.data.get("old_password")
        new_password = request.data.get("new_password")

        if not user.check_password(old_password):
            return Response(
                {"error": "Joriy parol noto'g'ri"}, status=status.HTTP_400_BAD_REQUEST
            )

        user.set_password(new_password)
        user.save()

        # Yangi token yaratish
        user.auth_token.delete()
        token = Token.objects.create(user=user)

        return Response(
            {"message": "Parol muvaffaqiyatli o'zgartirildi", "token": token.key}
        )
