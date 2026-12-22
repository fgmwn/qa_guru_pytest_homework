"""Общие параметры запуска: доступны при запуске всей папки hw."""

def pytest_addoption(parser):
    parser.addoption('--headless', action='store_true', help='Запуск Chrome без окна')
    parser.addoption('--pause', type=float, default=0, help='Пауза после действия, секунды')


