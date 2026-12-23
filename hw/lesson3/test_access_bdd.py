import allure
from pytest_bdd import given, parsers, scenarios, then, when

from hw.lesson3.access import can_edit

scenarios("access.feature")


@given(parsers.parse("пользователь с ролью {role}"), target_fixture="role")
def user_role(role):
    return role


@when("пользователь запрашивает доступ к редактированию", target_fixture="allowed")
def request_access(role):
    return can_edit(role)


@then(parsers.parse("результат проверки равен {result}"))
def check_access(allowed, result):
    with allure.step("Сравнить результат проверки с ожидаемым"):
        assert allowed == (result == "allowed")
