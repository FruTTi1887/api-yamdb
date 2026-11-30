from django.contrib.auth import get_user_model
from rest_framework import serializers
import re

USERNAME_REGEX = r'^[\w.@+-]+\Z'

User = get_user_model()


class UsernameValidatorMixin:
    def validate_username(self, value):
        if value.lower() == 'me':
            raise serializers.ValidationError('username "me" запрещен')
        if not re.match(USERNAME_REGEX, value):
            raise serializers.ValidationError(
                'Недопустимые символы в имени пользователя',
            )
        return value


class SignupSerializer(UsernameValidatorMixin, serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('email', 'username')
        extra_kwargs: dict = {
            'username': {'validators': []},
            'email': {'validators': []},
        }


class TokenSerializer(serializers.Serializer):
    username = serializers.CharField()
    confirmation_code = serializers.CharField()


class UserSerializer(UsernameValidatorMixin, serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            'username', 'email', 'first_name', 'last_name', 'role', 'bio',
        )
        read_only_fields = ('role',)


class UserAdminSerializer(UsernameValidatorMixin, serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            'username', 'email', 'first_name', 'last_name', 'role', 'bio',
        )
