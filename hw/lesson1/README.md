# Перенос Selenium Login на pytest

Исходник: `qa_guru_selenium_homework/hw/test_login.py` и его `LoginPage`.
Старая версия использовала unittest.TestCase, setUp и addCleanup.
Здесь Page Object сохранён, но подготовка браузера и страницы перенесена в фикстуры.
Ни unittest, ни ручной вызов тестов через main больше не нужны.

## Запуск из корня qa_guru_pytest_homework

```powershell
python -m pip install -r requirements.txt
python -m pytest hw/lesson1 -s
python -m pytest hw/lesson1 --headless
python -m pytest hw/lesson1 -s --pause=1
```

Из папки hw работает `python -m pytest lesson1 -s`: настройки берутся из родительского pytest.ini.

## Что применено и где

| Возможность | Пример в нашем коде |
|---|---|
| Обнаружение тестов | test_login.py, функции test_ и класс TestSuccessfulLogin без наследования от TestCase |
| session | browser_settings: общие параметры запуска |
| package | application_url: адрес пакета hw; scope выбран намеренно для упражнения |
| module | wrong_credentials_message: ожидаемое сообщение для файла тестов |
| class | account: неизменяемый Account для двух тестов класса |
| function | driver и login_page: новый браузер на каждый тест |
| return | Передача конфигурации, Account и Page Object |
| yield/finally | Передача браузера и гарантированное закрытие после теста |
| autouse | test_journal: запускается автоматически для каждого теста |
| tmp_path | Отдельный lifecycle.txt с началом и завершением теста |
| request | Имя теста, параметр viewport, чтение window_size |
| params и ids фикстуры | viewport: desktop и wide |
| mark.parametrize и pytest.param | Неверные данные с читаемыми именами случаев |
| dataclass | models.py: Account хранит тестовые данные |
| Маркеры | ui, smoke, negative, integration, viewport |
| Настройки pytest.ini | testpaths=hw, регистрация и строгая проверка маркеров |
| Внедрение зависимостей | login_page получает driver, тест получает login_page |
| Параметры командной строки | --headless и --pause |

Уровни package/module для простых значений добавлены сознательно по заданию: в маленьком реальном проекте можно обойтись меньшим числом фикстур. Фикстуры выполняются по запросу, autouse — автоматически. Область scope задаёт срок повторного использования ресурса, но не запускает фикстуру сама по себе.

## Выборочный запуск и работа с результатами

```powershell
python -m pytest hw/lesson1 -m smoke -s
python -m pytest hw/lesson1 -m negative --headless
python -m pytest hw/lesson1 -k "logout or wrong" --headless
python -m pytest hw/lesson1/test_login.py::TestSuccessfulLogin::test_valid_login -s
python -m pytest hw/lesson1 -x --headless
python -m pytest hw/lesson1 --maxfail=2 --headless
python -m pytest hw/lesson1 --lf --headless
python -m pytest hw/lesson1 --setup-show --headless
python -m pytest hw/lesson1 --collect-only
```

`--lf` использует кеш предыдущего запуска; если прошлых падений нет, по умолчанию запускает весь набор.
`--setup-show` показывает жизненный цикл фикстур, `-s` — наши сообщения.

## Проверки

Всего 11 случаев: вход, выход с проверкой после перезагрузки, два неверных сочетания учётных данных, пять вариантов пустых/коротких полей и два размера окна.
Негативный тест проходит, когда сайт правильно отклоняет ввод. Развилок по результату и проглатывания исключений в тестах нет.

Общий URL доступен через application_url; browser_settings передаётся по цепочке зависимостей, но браузер всегда отдельный. Класс не сохраняет состояние входа между тестами.
Журнал содержит время выполнения независимо от успешности теста. Это не отчёт о прохождении; итоговый статус показывает pytest.
Файл журнала находится во временной папке pytest, путь печатается с `-s`. Фикстура его не удаляет: pytest управляет временными каталогами.

По умолчанию собираются только наши тесты в hw. Учебные примеры запускаются явно, например:

```powershell
python -m pytest "PyTest 1/pytest_example_02/test_main.py" -s
```
