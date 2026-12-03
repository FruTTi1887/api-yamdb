from django.contrib.auth.models import AbstractUser
from django.contrib.auth.validators import UnicodeUsernameValidator
from django.db import models

from users.constants import (
    ADMIN, EMAIL_MAX_LENGTH, FIRST_NAME_MAX_LENGTH, LAST_NAME_MAX_LENGTH,
    MODERATOR, ROLE_CHOICES, ROLE_MAX_LENGTH, USER, USERNAME_MAX_LENGTH,
)
from users.validators import validate_not_me
from .managers import UserManager

username_validator = UnicodeUsernameValidator()


class User(AbstractUser):
    username = models.CharField(
        'Имя пользователя',
        max_length=USERNAME_MAX_LENGTH,
        unique=True,
        validators=[username_validator, validate_not_me],
    )
    email = models.EmailField(
        'Email', max_length=EMAIL_MAX_LENGTH, unique=True,
    )
    role = models.CharField(
        'Роль', max_length=ROLE_MAX_LENGTH,
        choices=ROLE_CHOICES, default=USER,
    )
    bio = models.TextField('Биография', blank=True, null=True)
    first_name = models.CharField(
        'Имя', max_length=FIRST_NAME_MAX_LENGTH, blank=True,
    )
    last_name = models.CharField(
        'Фамилия', max_length=LAST_NAME_MAX_LENGTH, blank=True,
    )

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
