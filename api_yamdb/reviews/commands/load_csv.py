import csv
import os

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from reviews.models import Category, Comment, Genre, Review, Title

User = get_user_model()
DATA_DIR = os.path.join(settings.BASE_DIR, 'static', 'data')


class Command(BaseCommand):
    help = 'Импорт данных из csv в БД'

    def handle(self, *args, **options):
        self.load_users()
        self.load_categories()
        self.load_genres()
        self.load_titles()
        self.load_reviews()
        self.load_comments()
        self.stdout.write(self.style.SUCCESS('Импорт завершён'))

    def _rows(self, name):
        with open(os.path.join(DATA_DIR, name), encoding='utf-8') as f:
            return list(csv.DictReader(f))

    def load_users(self):
        for row in self._rows('users.csv'):
            User.objects.get_or_create(
                id=row['id'],
                defaults={
                    'username': row['username'],
                    'email': row['email'],
                    'role': row.get('role', 'user'),
                },
            )

    def load_categories(self):
        for row in self._rows('category.csv'):
            Category.objects.get_or_create(
                id=row['id'],
                defaults={'name': row['name'], 'slug': row['slug']},
            )

    def load_genres(self):
        for row in self._rows('genre.csv'):
            Genre.objects.get_or_create(
                id=row['id'],
                defaults={'name': row['name'], 'slug': row['slug']},
            )

    def load_titles(self):
        for row in self._rows('titles.csv'):
            title, _ = Title.objects.get_or_create(
                id=row['id'],
                defaults={
                    'name': row['name'],
                    'year': row['year'],
                    'category_id': row['category'],
                    'description': row.get('description', ''),
                },
            )
            genre_ids = row.get('genre', '').split(',')
            title.genre.set([g for g in genre_ids if g])

    def load_reviews(self):
        for row in self._rows('review.csv'):
            Review.objects.get_or_create(
                id=row['id'],
                defaults={
                    'title_id': row['title_id'],
                    'author_id': row['author'],
                    'text': row['text'],
                    'score': row['score'],
                },
            )

    def load_comments(self):
        for row in self._rows('comments.csv'):
            Comment.objects.get_or_create(
                id=row['id'],
                defaults={
                    'review_id': row['review_id'],
                    'author_id': row['author'],
                    'text': row['text'],
                },
            )
