USER = 'user'
MODERATOR = 'moderator'
ADMIN = 'admin'

ROLE_CHOICES = (
    (USER, 'Пользователь'),
    (MODERATOR, 'Модератор'),
    (ADMIN, 'Администратор'),
)

FIRST_NAME_MAX_LENGTH = 150
LAST_NAME_MAX_LENGTH = 150
USERNAME_MAX_LENGTH = 150
EMAIL_MAX_LENGTH = 254
ROLE_MAX_LENGTH = 20


RESERVED_USERNAME = 'me'
USERNAME_REGEX = r'^[\w.@+-]+\Z'
