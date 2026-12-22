"""Учебные модели для демонстрации параметризации; внешнего API здесь нет."""
from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    name: str
    age: int


def user_id(user):
    return f'Пользователь({user.name},возраст={user.age})'


class TrainingAPI:
    def __init__(self, headers):
        self.headers = dict(headers)

    def get_admin_panel(self):
        token = self.headers.get('Authorization')
        if token is None:
            return 401, {'error': 'authentication_required'}
        if token == 'Bearer training-admin':
            return 200, {'access': 'admin'}
        return 403, {'error': 'forbidden'}


def register(first_name, last_name, age):
    if not first_name.strip() or not last_name.strip():
        raise ValueError('Имя и фамилия обязательны')
    if age < 18:
        raise ValueError('Регистрация доступна с 18 лет')
    return {'full_name': f'{first_name.strip()} {last_name.strip()}', 'age': age}
