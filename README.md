API YaMDb

REST API для сервиса отзывов на фильмы, книги, музыку и тд.
Возможность регистрации по email с поодтверждением кода и выдача JWT-токена
Разграниченные роли user, moderator, admin
Произвдения с категориями, жанрами, годом выпуска и рейтингом.
Отзывы с оценками
Комментарии к отзывам
Фильтрация произведений по категории, жанру, году и названию
Поиск по названию

Стек:
Python 3.11, Django 5.2, DRF 3.15, WimpleJWT, SQLite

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

Примеры запросов

Регистрация:

POST /api/v1/auth/signup/
Contetn-Type: application/json

{"username": "user1", "email": "email@example.com"}

Ответ:
{"username": "user1", "email": "email@example.com"}

-------------------------------------------------------------------------

Получение токена:

POST /api/v1/auth/token/
Content-Type: application/json

{"username": "user1", "confirmation_code": "<код из письма>"}

Ответ:
{"token": "EXAMPLEDsFvCXTifdsVCx..."}

--------------------------------------------------------

Список прооизведений:
GET /api/v1/titles/?genre=rock&year=2020
Authorization: Bearer <token>

Ответ:
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Пример",
      "year": 2020,
      "rating": 8,
      "description": "Описание",
      "genre": [{"name": "Рок", "slug": "rock"}],
      "category": {"name": "Музыка", "slug": "music"}
    }
  ]
}

Авторы:
Багров Владислав Александрович