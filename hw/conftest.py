"""Фикстуры pytest: подготовка ресурсов и внедрение зависимостей в тесты."""
import time
import pytest
from selenium import webdriver
from hw.models import Account
from hw.pages.login_page import LoginPage


def pytest_addoption(parser):
    parser.addoption('--headless', action='store_true', help='Запуск Chrome без окна')
    parser.addoption('--pause', type=float, default=0, help='Пауза после действия, секунды')


@pytest.fixture(scope='session')
def browser_settings(pytestconfig):
    """Один раз на запуск. return подходит для данных без очистки."""
    pause = pytestconfig.getoption('--pause')
    if pause < 0:
        raise pytest.UsageError('--pause должен быть неотрицательным')
    print('\n[session] Подготовлены настройки Chrome', flush=True)
    return {'headless': pytestconfig.getoption('--headless'), 'pause': pause}


@pytest.fixture(scope='package')
def application_url(browser_settings):
    # Scope package показан намеренно для задания: для константы он не обязателен.
    print('\n[package] Адрес приложения доступен пакету hw', flush=True)
    yield LoginPage.URL
    print('\n[package] Тесты пакета hw завершены', flush=True)


@pytest.fixture(scope='module')
def wrong_credentials_message():
    # Общее ожидаемое сообщение для тестов одного файла.
    return 'Wrong login or password'


@pytest.fixture(scope='class')
def account():
    """Неизменяемые данные разделяют тесты класса; браузер остаётся отдельным."""
    print('\n[class] Подготовлен учебный пользователь', flush=True)
    return Account(login='user1', password='password1')


@pytest.fixture(params=[(1400, 1000), (1920, 1080)], ids=['desktop', 'wide'])
def viewport(request):
    """Параметризация фикстуры: каждый запрос теста разворачивается в два случая."""
    return request.param


@pytest.fixture
def driver(browser_settings, request):
    options = webdriver.ChromeOptions()
    if browser_settings['headless']:
        options.add_argument('--headless=new')
    # Читаем метку теста через request — динамическая настройка окружения.
    marker = request.node.get_closest_marker('window_size')
    width, height = marker.args if marker else (1400, 1000)
    options.add_argument(f'--window-size={width},{height}')
    browser = webdriver.Chrome(options=options)
    try:
        browser.set_window_size(width, height)
        yield browser  # Объект браузера передаётся тесту и другим фикстурам.
    finally:
        browser.quit()  # Работает и после падения проверки теста.
        print('[function] Chrome закрыт', flush=True)


@pytest.fixture
def login_page(driver, application_url, browser_settings):
    page = LoginPage(driver, pause=browser_settings['pause'])
    page.URL = application_url
    page.open()
    return page


@pytest.fixture(autouse=True)
def test_journal(request, tmp_path):
    """Без явного запроса каждым тестом: лог и измерение полного жизненного цикла."""
    started = time.perf_counter()
    journal = tmp_path / 'lifecycle.txt'
    journal.write_text(f'START {request.node.nodeid}\n', encoding='utf-8')
    print(f'\n[autouse] СТАРТ {request.node.name}', flush=True)
    try:
        yield journal
    finally:
        duration = time.perf_counter() - started
        with journal.open('a', encoding='utf-8') as stream:
            stream.write(f'FINISH {duration:.3f}s\n')
        print(f'[autouse] ЗАВЕРШЁН {request.node.name}: {duration:.3f} с; журнал {journal}', flush=True)
        # tmp_path управляется pytest; файл полезен для просмотра после запуска.
