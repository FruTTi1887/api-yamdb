from django.core.exceptions import ValidationError

from .constants import RESERVED_USERNAME


def validate_not_me(value):
    if value == RESERVED_USERNAME:
        raise ValidationError(
            f'Имя "{RESERVED_USERNAME}" использовать нельзя.'
        )
    return value
