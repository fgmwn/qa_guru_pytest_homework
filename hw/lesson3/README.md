# Домашнее задание по Allure

Запускай команды из корня репозитория `qa_guru_pytest_homework`.

```powershell
python -m pip install -r requirements.txt
python -m pytest hw/lesson3 --alluredir allure-results --clean-alluredir
allure serve allure-results
```

Учебный пример моделирует доступ администратора, обычного пользователя и гостя. Pytest перебирает комбинации ролей и действий, а фикстура создаёт пользователей и очищает список после каждого теста. Один сценарий пропускается через `skip`, один демонстрирует ожидаемое падение через `xfail`.

Открой карточку проверки доступа в отчёте. В ней видны параметры, шаги, ссылки, вложения JSON, XML, HTML и TEXT, а также перехваченные `stdout`, `stderr` и лог. Чтобы `print` попал в отчёт, оставь стандартный захват вывода pytest включённым.

Файл `access.feature` описывает два BDD-сценария. Их шаги из `test_access_bdd.py` вызывают ту же функцию проверки доступа, что и обычные тесты. Покрытие этой функции измеряется отдельно от самих тестов.

```powershell
python -m pytest hw/lesson3 --cov=hw.lesson3.access --cov-report=term-missing
```

Для браузерных тестов авторизации в этом же репозитории используй:

```powershell
python -m pytest hw/lesson1 --headless --alluredir allure-results --clean-alluredir
allure serve allure-results
```

В репозитории `qa_guru_selenium_homework` запусти:

```powershell
python -m pip install -r requirements.txt
python -m pytest hw --alluredir allure-results --clean-alluredir
allure serve allure-results
```

Хук `pytest_runtest_makereport` снимает экран при ошибке, пока Chrome открыт. Флаг `--clean-alluredir` очищает папку результатов предыдущего запуска перед записью нового.
