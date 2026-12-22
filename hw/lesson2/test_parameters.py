import json
import pytest
from hw.lesson2.examples import User, user_id, register


@pytest.mark.parametrize('user', [User('Иван', 20), User('Ольга', 35)], ids=user_id)
def test_russian_ids(user):
    assert user.age >= 18
    assert user.name.strip()


@pytest.mark.parametrize('api_client,headers,status,body', [
    pytest.param('User', {'Authorization': 'Bearer training-user'}, 403, {'error': 'forbidden'}, id='User'),
    pytest.param('Admin', {'Authorization': 'Bearer training-admin'}, 200, {'access': 'admin'}, id='Admin'),
    pytest.param('Guest', {}, 401, {'error': 'authentication_required'}, id='Guest'),
], indirect=['api_client'])
def test_api_authorization(api_client, headers, status, body):
    assert api_client.headers == headers
    actual_status, actual_body = api_client.get_admin_panel()
    assert actual_status == status
    assert actual_body == body


def test_file_scenario(case_file):
    text = case_file.read_text(encoding='utf-8')
    assert text.strip(), f'Пустой сценарий: {case_file.name}'
    if case_file.suffix.lower() == '.json':
        # Это выбор парсера по формату файла, не ветвление по успешности проверки.
        data = json.loads(text)
        assert isinstance(data, dict)
        assert isinstance(data['name'], str)
        assert data['name'].strip()
        assert isinstance(data['age'], int)
        assert data['age'] >= 18


@pytest.mark.parametrize('first_name', ['Иван', 'Анна'], ids=lambda v: f'Имя={v}')
@pytest.mark.parametrize('last_name', ['Иванов', 'Петрова'], ids=lambda v: f'Фамилия={v}')
@pytest.mark.parametrize('age', [18, 35], ids=lambda v: f'Возраст={v}')
def test_registration_combinations(first_name, last_name, age):
    actual = register(first_name, last_name, age)
    assert actual == {'full_name': f'{first_name} {last_name}', 'age': age}


@pytest.mark.parametrize('age', [0, 17], ids=['нулевой-возраст', 'младше-18'])
def test_registration_rejects_underage(age):
    with pytest.raises(ValueError, match='с 18 лет'):
        register('Иван', 'Иванов', age)


def test_selected_environment(environment, pytestconfig):
    assert environment == pytestconfig.getoption('--env')
    assert environment in {'dev', 'staging', 'prod'}
