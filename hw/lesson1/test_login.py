import allure
import pytest

pytestmark = [
    pytest.mark.ui,
    allure.epic("Selenium"),
    allure.feature("Авторизация"),
]


class TestSuccessfulLogin:
    @pytest.mark.smoke
    @pytest.mark.window_size(1600, 1000)
    @allure.title("Вход с верными данными")
    def test_valid_login(self, login_page, account, driver):
        login_page.login(account.login, account.password)
        assert login_page.get_welcome_message() == f'Welcome, {account.login}!'
        assert not login_page.is_form_visible()
        assert login_page.is_logout_visible()
        assert driver.get_window_size()['width'] == 1600

    @pytest.mark.integration
    @allure.title("Выход из аккаунта")
    def test_logout(self, login_page, account):
        login_page.login(account.login, account.password)
        assert login_page.get_welcome_message() == f'Welcome, {account.login}!'
        login_page.logout()
        assert login_page.is_form_visible()
        assert not login_page.is_success_visible()
        assert login_page.get_login_value() == ''
        assert login_page.get_password_value() == ''
        login_page.refresh()
        assert login_page.is_form_visible()
        assert not login_page.is_success_visible()


@pytest.mark.negative
@pytest.mark.parametrize('login,password', [
    pytest.param('user2', 'password1', id='wrong-login'),
    pytest.param('user1', 'password2', id='wrong-password'),
])
@allure.title("Неверные учётные данные ({param_id})")
def test_wrong_credentials(login_page, wrong_credentials_message, login, password):
    login_page.login(login, password)
    assert login_page.get_error_message() == wrong_credentials_message
    assert login_page.is_form_visible()
    assert not login_page.is_success_visible()


@pytest.mark.negative
@pytest.mark.parametrize('login,password,expected', [
    pytest.param('', '', 'Login and password are required (minimum 3 and 6 characters)', id='empty-both'),
    pytest.param('', 'password1', 'Login is required (minimum 3 characters)', id='empty-login'),
    pytest.param('user1', '', 'Password is required (minimum 6 characters)', id='empty-password'),
    pytest.param('ab', 'password1', 'Login must be at least 3 characters', id='short-login'),
    pytest.param('user1', '12345', 'Password must be at least 6 characters', id='short-password'),
])
@allure.title("Валидация полей входа ({param_id})")
def test_invalid_fields(login_page, login, password, expected):
    login_page.login(login, password)
    assert login_page.get_error_message() == expected
    assert login_page.is_form_visible()
    assert not login_page.is_success_visible()


@pytest.mark.viewport
@allure.title("Вход при разных размерах окна ({param_id})")
def test_form_at_different_window_sizes(driver, login_page, viewport):
    driver.set_window_size(*viewport)
    assert login_page.is_form_visible()
    login_page.login('user1', 'password1')
    assert login_page.get_welcome_message() == 'Welcome, user1!'
    assert login_page.is_logout_visible()
