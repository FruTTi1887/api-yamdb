USER = 'user'
MODERATOR = 'moderator'
ADMIN = 'admin'

ROLE_CHOICES = (
    (USER, 'Пользователь'),
    (MODERATOR, 'Модератор'),
    (ADMIN, 'Администратор'),
)

NAME_MAX_LENGTH = 256
SLUG_MAX_LENGTH = 50
USERNAME_MAX_LENGTH = 150
EMAIL_MAX_LENGTH = 254
ROLE_MAX_LENGTH = 20

SCORE_MIN = 1
SCORE_MAX = 10

RESERVED_USERNAME = 'me'
