from django.contrib.auth.models import AbstractUser
from django.contrib.auth.validators import UnicodeUsernameValidator
from django.core.validators import RegexValidator
from django.db import models

from api.constants import (
    ADMIN, EMAIL_MAX_LENGTH, MODERATOR, RESERVED_USERNAME,
    ROLE_CHOICES, ROLE_MAX_LENGTH, USER, USERNAME_MAX_LENGTH,
)
from .managers import UserManager


username_validator = UnicodeUsernameValidator()


def validate_not_me(value):
    if value == RESERVED_USERNAME:
        raise RegexValidator(
            message=f'Имя "{RESERVED_USERNAME}" использовать нельзя.'
        )
    return value


class User(AbstractUser):
    username = models.CharField(
        'Имя пользователя',
        max_length=USERNAME_MAX_LENGTH,
        unique=True,
        validators=[username_validator],
    )
    email = models.EmailField(
        'Email',
        max_length=EMAIL_MAX_LENGTH,
        unique=True
    )
    role = models.CharField(
        'Роль', max_length=ROLE_MAX_LENGTH,
        choices=ROLE_CHOICES, default=USER,
    )
    bio = models.TextField('Биография', blank=True, null=True)
    first_name = models.CharField('Имя', max_length=150, blank=True)
    last_name = models.CharField('Фамилия', max_length=150, blank=True)

    objects = UserManager()

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        ordering = ('username',)

    def __str__(self):
        return self.username

    @property
    def is_admin(self):
        return self.role == ADMIN or self.is_superuser or self.is_staff

    @property
    def is_moderator(self):
        return self.role == MODERATOR
