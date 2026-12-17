# Трекер личных финансов (Finance Tracker CLI)

## 1. Описание проекта

«Трекер личных финансов» — консольное приложение на Python для учёта и анализа личных доходов и расходов.»

Программа позволяет:
- загружать транзакции из JSON-файла;
- рассчитывать общие доходы и расходы;
- определять текущий баланс;
- анализировать расходы по категориям;
- вычислять средний расход;
- фильтровать транзакции по категории, сумме и дате;
- сохранять результаты обработки в файл.

## 2. Предметная область

Предметная область проекта — управление личными финансами.

Основными объектами являются финансовые транзакции. Каждая транзакция содержит сумму, категорию, дату и тип операции.

Типы операций:
- `income` — доход;
- `expense` — расход.

Программа помогает анализировать финансовое состояние и контролировать расходы.

## 3. Структура каталогов

```text
finance-tracker-cli/
│
├── data/
│   ├── input.json
│   ├── output.json
│   └── app.log
│
├── examples/
│   └── demo_usage.sh
│
├── src/
│   └── finance_tracker/
│       ├── __init__.py
│       ├── logger.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
│
├── tests/
│   ├── __init__.py
│   ├── test_factories.py
│   ├── test_analyzer.py
│   └── test_pipeline.py
│
├── main.py
├── README.md
├── REPORT.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

### Назначение основных модулей

- `main.py` — запуск приложения и обработка аргументов командной строки.
- `analyzer.py` — загрузка и анализ финансовых транзакций.
- `transformers.py` — фабрики фильтров.
- `tools.py` — декораторы для логирования, подсчёта вызовов и измерения времени.
- `processor.py` — конвейер обработки транзакций.
- `logger.py` — настройка логирования.
- `tests/` — автоматические тесты.
- `data/` — входные данные, результаты обработки и журналы.

## 4. Установка и запуск

Клонирование репозитория:

```bash
git clone ССЫЛКА_НА_РЕПОЗИТОРИЙ
```

Переход в папку проекта:

```bash
cd finance-tracker-cli
```

Создание виртуального окружения:

```bash
python -m venv .venv
```

Установка зависимостей:

```bash
pip install -r requirements.txt
```

## 5. Формат входного файла

Входные данные хранятся в формате JSON в файле `data/input.json`.

Пример содержимого:

```json
[
    {
        "amount": 60000,
        "category": "зарплата",
        "date": "2026-11-05",
        "type": "income"
    },
    {
        "amount": 15000,
        "category": "аренда",
        "date": "2026-11-06",
        "type": "expense"
    },
    {
        "amount": 6000,
        "category": "продукты",
        "date": "2026-11-07",
        "type": "expense"
    }
]
```

Каждая транзакция содержит:
- `amount` — сумма операции;
- `category` — категория;
- `date` — дата операции в формате ГГГГ-ММ-ДД;
- `type` — тип операции (`income` или `expense`).

## 6. Примеры запуска

Все команды выполняются из корневой папки проекта.

### 1. Просмотр общей статистики

```bash
python main.py --mode stats
```

### 2. Анализ доходов и расходов

```bash
python main.py --mode analyze
```

### 3. Фильтрация по категории

```bash
python main.py --mode stats --category продукты
```

### 4. Фильтрация по минимальной сумме

```bash
python main.py --mode stats --min-amount 2000
```

### 5. Фильтрация по датам

```bash
python main.py --mode stats --start 2026-11-01 --end 2026-11-30
```

### 6. Обработка и сохранение результата

```bash
python main.py --mode process --output data/output.json
```

### 7. Подробное логирование

```bash
python main.py --mode stats --verbose
```

## 7. Аргументы командной строки

| Аргумент | Назначение | Пример |
|---|---|---|
| `-i`, `--input` | Путь к входному JSON-файлу | `--input data/input.json` |
| `-o`, `--output` | Путь для сохранения результата | `--output data/output.json` |
| `--mode` | Режим работы программы | `--mode stats` |
| `--category` | Фильтр по категории | `--category продукты` |
| `--min-amount` | Минимальная сумма операции | `--min-amount 2000` |
| `--start` | Начальная дата фильтрации | `--start 2026-11-01` |
| `--end` | Конечная дата фильтрации | `--end 2026-11-30` |
| `-v`, `--verbose` | Подробное логирование | `--verbose` |
| `-h`, `--help` | Справка по командам | `--help` |

Доступные режимы:
- `stats` — общая статистика;
- `analyze` — анализ доходов и расходов;
- `process` — обработка и сохранение данных.

## 8. Логирование

В приложении используется модуль `logging`.

Поддерживаются уровни:
- `DEBUG` — подробная информация;
- `INFO` — основные события программы;
- `WARNING` — предупреждения;
- `ERROR` — ошибки.

Логи выводятся в консоль и сохраняются в `data/app.log`.

Для включения подробного логирования используется аргумент `--verbose`.

## 9. Запуск тестов

Для запуска всех тестов:

```bash
pytest -v
```

Для проверки покрытия кода:

```bash
coverage run -m pytest tests/ -v
coverage report
```

Текущее покрытие кода: 99%.

## 10. Профилирование

Для анализа производительности используется `cProfile`:

```bash
python -m cProfile -s cumulative main.py --mode stats
```

Для измерения времени выполнения отдельных функций используется `timeit`.

Пример:

```bash
python -m timeit -n 1000 -r 5 -s "import sys; sys.path.insert(0, 'src'); from finance_tracker.analyzers.analyzer import FinanceTracker; data=[{'amount': 1000.0, 'category': 'продукты', 'date': '2026-11-05', 'type': 'expense'} for _ in range(1000)]; tracker=FinanceTracker(data)" "tracker.total_expense()"
```

## 11. Обработка ошибок

В программе предусмотрена обработка основных ошибочных ситуаций:

- `FileNotFoundError` — входной файл не найден.
- `PermissionError` — отсутствуют права доступа к файлу.
- `ValueError` — некорректные данные или ошибка чтения JSON.
- `KeyError` — отсутствует необходимое поле транзакции.
- `argparse` — проверка корректности аргументов командной строки.

При возникновении ошибки программа выводит понятное сообщение вместо полного traceback.

### Коды завершения программы

| Код | Значение |
|---|---|
| 0 | Программа завершилась успешно |
| 1 | Файл не найден или нет доступа |
| 2 | Ошибка аргументов командной строки |
| 3 | Ошибка обработки данных |

### Пример обработки ошибки

Команда:

```bash
python main.py --input data/missing.json --mode stats
```

Результат:

```text
2026-12-16 18:38:19,498 - INFO - Вызвана функция: wrapper
2026-12-16 18:38:19,498 - ERROR - Файл не найден: data/missing.json
```

Код завершения:

```bash
$LASTEXITCODE
```
Программа завершает работу с кодом 1.

Команда:

```bash
python main.py --mode wrong 
```

Результат:

```text
usage: main.py [-h] [-i INPUT] [-o OUTPUT] [--mode {process,analyze,stats}] [--category CATEGORY] [--min-amount MIN_AMOUNT] [--start START] [--end END] [-v]
main.py: error: argument --mode: invalid choice: 'wrong' (choose from 'process', 'analyze', 'stats')
```

Код завершения:

```bash
$LASTEXITCODE
```
Программа завершает работу с кодом 2.

## 12. Используемые технологии

- Python 3
- argparse
- pathlib
- logging
- json
- csv
- pytest
- coverage
- cProfile
- timeit
- Git

## Разработка

Анализ финансов позволяет отслеживать доходы, расходы и текущий баланс пользователя.
Проект разработан на Python с использованием модульной архитектуры.
Для обработки финансовых транзакций применяются фабрики функций,
декораторы и конвейер обработки данных.

## 13. Репозиторий

GitHub: https://github.com/Shiryaeva-Anya/finance-tracker-cli.git

## 14. Автор

Автор: Ширяева Анна Николаевна  
Группа: ИТ-3