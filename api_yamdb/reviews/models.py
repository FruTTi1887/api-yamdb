from django.contrib.auth import get_user_model
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from reviews.constants import (
    NAME_MAX_LENGTH,
    SCORE_MAX,
    SCORE_MIN,
    SLUG_MAX_LENGTH,
    COMMENT_STR_PREVIEW_LENGTH,
)
from reviews.validators import validate_year

User = get_user_model()


class AbstractNameSlug(models.Model):
    name = models.CharField('Название', max_length=NAME_MAX_LENGTH)
    slug = models.SlugField('Слаг', max_length=SLUG_MAX_LENGTH, unique=True)

    class Meta:
        abstract = True
        ordering = ('name',)

    def __str__(self):
        return self.name


class Category(AbstractNameSlug):
    class Meta(AbstractNameSlug.Meta):
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class Genre(AbstractNameSlug):
    class Meta(AbstractNameSlug.Meta):
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'


class Title(models.Model):
    name = models.CharField('Название', max_length=NAME_MAX_LENGTH)
    year = models.SmallIntegerField(
        'Год выпуска', validators=[validate_year],
    )
    description = models.TextField('Описание', blank=True, null=True)
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='titles', verbose_name='Категория',
    )
    genre = models.ManyToManyField(
        Genre, related_name='titles', blank=True, verbose_name='Жанры',
    )

    class Meta:
        verbose_name = 'Произведение'
        verbose_name_plural = 'Произведения'
        ordering = ('name',)
        default_related_name = 'titles'

    def __str__(self):
        return self.name


class AbstractTextAuthor(models.Model):
    text = models.TextField('Текст')
    author = models.ForeignKey(
        User, on_delete=models.CASCADE, verbose_name='Автор',
    )
    pub_date = models.DateTimeField('Дата публикации', auto_now_add=True)

    class Meta:
        abstract = True
        ordering = ('-pub_date',)


class Review(AbstractTextAuthor):
    title = models.ForeignKey(
        Title, on_delete=models.CASCADE, verbose_name='Произведение',
    )
    score = models.PositiveSmallIntegerField(
        'Оценка',
        validators=[
            MinValueValidator(SCORE_MIN),
            MaxValueValidator(SCORE_MAX),
        ],
    )

    class Meta(AbstractTextAuthor.Meta):
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        default_related_name = 'reviews'
        constraints = [
            models.UniqueConstraint(
                fields=['title', 'author'], name='unique_review'
            )
        ]

    def __str__(self):
        return f'{self.author} -> {self.title}: {self.score}'


class Comment(AbstractTextAuthor):
    review = models.ForeignKey(
        Review, on_delete=models.CASCADE, verbose_name='Отзыв',
    )

    class Meta(AbstractTextAuthor.Meta):
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'
        default_related_name = 'comments'

    def __str__(self):
        return f'{self.author}: {self.text[:COMMENT_STR_PREVIEW_LENGTH]}'
