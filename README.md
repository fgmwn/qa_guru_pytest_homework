# qa_guru_pytest_homework

Учебный проект модуля Pytest & Allure Report курса QA GURU.

- `PyTest 1/` — материалы и примеры первого урока, включая документы.
- `hw/` — наши решения домашних заданий.

## Установка зависимостей

```powershell
python -m pip install -r requirements.txt
```

Сейчас примерам нужен только pytest. dataclasses, time и другие используемые стандартные модули устанавливать отдельно не нужно.

## Запуск из корня проекта

```powershell
python -m pytest "PyTest 1/pytest_example_01" -v -s
python -m pytest "PyTest 1/pytest_example_02" -v -s
```

Примеры могут намеренно демонстрировать ошибки и предупреждения. Папка hw пока содержит только заготовку для решений.
