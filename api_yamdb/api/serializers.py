import re

from django.contrib.auth import get_user_model
from django.db.models import Avg
from django.utils import timezone
from rest_framework import serializers

from api.constants import (RESERVED_USERNAME, USERNAME_MAX_LENGTH)
from reviews.models import Category, Comment, Genre, Review, Title

User = get_user_model()

USERNAME_REGEX = r'^[\w.@+-]+\Z'


class UsernameValidatorMixin:
    def validate_username(self, value):
        if value == RESERVED_USERNAME:
            raise serializers.ValidationError(
                f'Имя "{RESERVED_USERNAME}" использовать нельзя.'
            )
        if not re.match(USERNAME_REGEX, value):
            raise serializers.ValidationError(
                'Недопустимые символы в имени пользователя.'
            )
        return value


class SignupSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=USERNAME_MAX_LENGTH)
    email = serializers.EmailField(max_length=254)

    def validate_username(self, value):
        if value == RESERVED_USERNAME:
            raise serializers.ValidationError(
                f'Имя "{RESERVED_USERNAME}" использовать нельзя.'
            )
        if not re.match(USERNAME_REGEX, value):
            raise serializers.ValidationError(
                'Недопустимые символы в имени пользователя.'
            )
        return value

    def validate(self, data):
        username = data['username']
        email = data['email']
        if User.objects.filter(username=username, email=email).exists():
            return data
        if User.objects.filter(username=username).exists():
            raise serializers.ValidationError(
                {'username': 'Это имя уже занято.'}
            )
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError(
                {'email': 'Этот email уже занят.'}
            )
        return data


class TokenSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=USERNAME_MAX_LENGTH)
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


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('name', 'slug')


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ('name', 'slug')


class TitleReadSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    genre = GenreSerializer(many=True, read_only=True)
    rating = serializers.IntegerField(read_only=True, default=None)

    class Meta:
        model = Title
        fields = (
            'id', 'name', 'year', 'rating', 'description',
            'genre', 'category',
        )


class TitleWriteSerializer(serializers.ModelSerializer):
    year = serializers.IntegerField()
    category = serializers.SlugRelatedField(
        slug_field='slug', queryset=Category.objects.all(),
    )
    genre = serializers.SlugRelatedField(
        slug_field='slug', queryset=Genre.objects.all(),
        many=True, allow_empty=False,
    )

    class Meta:
        model = Title
        fields = ('id', 'name', 'year', 'description', 'genre', 'category')

    def validate_year(self, value):
        if value > timezone.now().year:
            raise serializers.ValidationError(
                'Год не может быть в будущем.'
            )
        return value

    def to_representation(self, instance):
        instance = Title.objects.annotate(
            rating=Avg('reviews__score'),
        ).filter(pk=instance.pk).first()
        return TitleReadSerializer(instance, context=self.context).data


class ReviewSerializer(serializers.ModelSerializer):
    author = serializers.SlugRelatedField(
        slug_field='username', read_only=True,
    )

    class Meta:
        model = Review
        fields = ('id', 'text', 'author', 'score', 'pub_date')
        read_only_fields = ('author', 'pub_date')

    def validate(self, data):
        request = self.context.get('request')
        if request and request.method == 'POST':
            title_id = self.context['view'].kwargs.get('title_id')
            if Review.objects.filter(
                title_id=title_id, author=request.user,
            ).exists():
                raise serializers.ValidationError(
                    'Вы уже оставили отзыв на это произведение.'
                )
        return data


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.SlugRelatedField(
        slug_field='username', read_only=True,
    )

    class Meta:
        model = Comment
        fields = ('id', 'text', 'author', 'pub_date')
        read_only_fields = ('author', 'pub_date')
