import allure


@allure.step("Проверить доступ для роли {role}")
def can_edit(role):
    print(f"Проверяем права: {role}")
    return role == "admin"
