from random import choice

from django.contrib.auth import get_user_model


def get_random_user():
    user_model = get_user_model()
    users = list(user_model.objects.all())

    if users:
        return choice(users)
    return None
