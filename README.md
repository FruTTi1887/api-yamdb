API YaMDb

REST API для сервиса отзывов на фильмы, книги, музыку и тд.

Стек:
Python, Django, DRF, WimpleJWT, SQLite

Запуск:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py load_csv
python manage.py runserver

Эндпоинты
/api/v1/auth/signup/, /api/v1/auth/token/
/api/v1/users/, /api/v1/users/me/
/api/v1/categories/, /api/v1/genres/, /api/v1/titles/
/api/v1/titles/{id}/reviews/
/api/v1/titles/{id}/reviews/{id}/comments/