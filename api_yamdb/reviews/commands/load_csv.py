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
        loaders = {
            'users.csv': self.load_users(),
            'category.csv': self.load_categories(),
            'genre.csv': self.load_genres(),
            'titles.csv': self.load_titles(),
            'review.csv': self.load_reviews(),
            'comments.csv': self.load_comments(),
        }
        for filename, loader in loaders.items():
            loader(filename)
        self.stdout.write(self.style.SUCCESS('Импорт завершён'))

    def _rows(self, name):
        with open(os.path.join(DATA_DIR, name), encoding='utf-8') as f:
            return list(csv.DictReader(f))

    def load_users(self, filename):
        for row in self._rows(filename):
            User.objects.get_or_create(
                id=row['id'],
                defaults={
                    'username': row['username'],
                    'email': row['email'],
                    'role': row.get('role', 'user'),
                },
            )

    def load_categories(self, filename):
        for row in self._rows(filename):
            Category.objects.get_or_create(
                id=row['id'],
                defaults={'name': row['name'], 'slug': row['slug']},
            )

    def load_genres(self, filename):
        for row in self._rows(filename):
            Genre.objects.get_or_create(
                id=row['id'],
                defaults={'name': row['name'], 'slug': row['slug']},
            )

    def load_titles(self, filename):
        for row in self._rows(filename):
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

    def load_reviews(self, filename):
        for row in self._rows(filename):
            Review.objects.get_or_create(
                id=row['id'],
                defaults={
                    'title_id': row['title_id'],
                    'author_id': row['author'],
                    'text': row['text'],
                    'score': row['score'],
                },
            )

    def load_comments(self, filename):
        for row in self._rows(filename):
            Comment.objects.get_or_create(
                id=row['id'],
                defaults={
                    'review_id': row['review_id'],
                    'author_id': row['author'],
                    'text': row['text'],
                },
            )
