import json
import logging
import sys

import allure
import pytest

from hw.lesson3.access import can_edit


@pytest.fixture
def make_user():
    users = []

    def create(role):
        user = {"role": role}
        users.append(user)
        print(f"Создан пользователь: {role}")
        return user

    yield create
    print(f"Удаляем пользователей: {len(users)}")
    users.clear()


@pytest.fixture
def access_role(request):
    return request.param


@allure.epic("Учебный проект")
@allure.feature("Роли")
@allure.story("Доступ к редактированию")
@allure.title("Права пользователя: {param_id}")
@allure.description("Учебная модель доступа без сервера.")
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("demo")
@allure.label("owner", "QA")
@allure.link("https://allurereport.org/", name="Документация Allure")
@allure.issue("https://example.com/issues/1", name="Учебная ссылка на дефект")
@allure.testcase("https://example.com/cases/1", name="Учебная ссылка на кейс")
@pytest.mark.parametrize("access_role", ["admin", "user", "guest"], indirect=True)
@pytest.mark.parametrize("operation", ["create", "update"])
def test_access(make_user, access_role, operation, tmp_path):
    with allure.step("Подготовить пользователя"):
        user = make_user(access_role)
        allure.dynamic.parameter("Действие", operation)
        allure.dynamic.tag(operation)
        allure.dynamic.link("https://example.com/", name="Адрес учебной системы")
        logging.getLogger(__name__).warning("Проверяется роль %s", access_role)
        print("Учебное сообщение в stderr", file=sys.stderr)
        file = tmp_path / "user.json"
        file.write_text(json.dumps(user), encoding="utf-8")
        allure.attach.file(str(file), "Данные пользователя", allure.attachment_type.JSON)
    with allure.step("Проверить результат"):
        actual = can_edit(user["role"])
        allure.attach(str(actual), "Доступ", allure.attachment_type.TEXT)
        allure.attach(f"<access>{actual}</access>", "Ответ XML", allure.attachment_type.XML)
        allure.attach(f"<p>{actual}</p>", "Ответ HTML", allure.attachment_type.HTML)
        assert actual == {"admin": True, "user": False, "guest": False}[access_role]


@allure.title("Демонстрация статусов отчёта")
@pytest.mark.parametrize("role,expected", [
    pytest.param("admin", True, id="passed"),
    pytest.param("guest", True, id="known-mismatch",
                 marks=pytest.mark.xfail(strict=True, reason="Учебное несовпадение ожидания")),
    pytest.param("editor", False, id="planned-role",
                 marks=pytest.mark.skip(reason="Учебная демонстрация пропуска")),
])
def test_report_status(role, expected):
    assert can_edit(role) == expected


def test_dynamic_metadata(make_user):
    allure.dynamic.title("Сравнение прав администратора и гостя")
    allure.dynamic.feature("Роли")
    allure.dynamic.story("Разные роли в одном тесте")
    allure.dynamic.description("Фабрика создаёт двух пользователей за один запуск теста.")
    allure.dynamic.severity(allure.severity_level.NORMAL)
    assert can_edit(make_user("admin")["role"])
    assert not can_edit(make_user("guest")["role"])
