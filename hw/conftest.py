"""Общие параметры запуска: доступны при запуске всей папки hw."""

import logging

import allure
import pytest
from selenium.common.exceptions import WebDriverException

def pytest_addoption(parser):
    parser.addoption('--headless', action='store_true', help='Запуск Chrome без окна')
    parser.addoption('--pause', type=float, default=0, help='Пауза после действия, секунды')


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    if report.failed and report.when in {"setup", "call"}:
        driver = item.funcargs.get("driver")
        if driver is None:
            driver = getattr(item.instance, "driver", None)
        if driver is not None:
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name="Экран браузера при ошибке",
                    attachment_type=allure.attachment_type.PNG,
                )
            except WebDriverException:
                logging.getLogger(__name__).exception("Не удалось снять экран браузера")
    return report
