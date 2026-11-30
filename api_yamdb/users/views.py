import random

from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import AccessToken

from .serializers import SignupSerializer, TokenSerializer

User = get_user_model()


@api_view(['POST'])
@permission_classes([AllowAny])
def signup(request):
    serializer = SignupSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    username = serializer.validated_data['username']
    email = serializer.validated_data['email']

    user = User.objects.filter(username=username).first()
    if user is None:
        if User.objects.filter(email=email).exists():
            return Response(
                {'email': ['Email уже занят']},
                status=status.HTTP_400_BAD_REQUEST,
            )
        user = User(username=username, email=email)
    elif user.email != email:
        return Response(
            {'email': ['Пользователь с таким именем уже существует']},
            status=status.HTTP_400_BAD_REQUEST,
        )

    code = str(random.randint(100000, 999999))
    user.set_password(code)
    user.save()
    send_mail(
        'Код подтверждения YaMDb',
        f'Ваш код: {code}',
        None,
        [email],
        fail_silently=False,
    )
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([AllowAny])
def get_token(request):
    serializer = TokenSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    username = serializer.validated_data['username']
    code = serializer.validated_data['confirmation_code']

    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        return Response(
            {'username': ['Пользователь не найден']},
            status=status.HTTP_404_NOT_FOUND,
        )

    if not user.check_password(code):
        return Response(
            {'confirmation_code': ['Неверный код']},
            status=status.HTTP_400_BAD_REQUEST,
        )

    token = AccessToken.for_user(user)
    return Response({'token': str(token)}, status=status.HTTP_200_OK)
