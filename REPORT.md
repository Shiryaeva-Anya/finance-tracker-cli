# Итоговый проект: Трекер личных финансов

> Разработка профессиональной консольной утилиты  
> Курс «Программирование на Python»

---

## 1. Титульная часть

| Поле | Значение                                       |
|---|------------------------------------------------|
| Название проекта | `finance-tracker-cli` — Трекер личных финансов |
| Предметная область | Учёт и анализ личных финансов                  |
| Автор | Ширяева Анна                                   |
| Группа | ИТ-3                                           |
| Репозиторий | https://github.com/Shiryaeva-Anya/finance-tracker-cli.git                             |
| Дата сдачи | 16.12.2026                                     |
| Версия | 1.0.0                                          |

---

## 2. Описание предметной области

### 2.1. Что делает проект

«Трекер личных финансов» — консольное приложение для учёта и анализа доходов и расходов пользователя.

Программа позволяет загружать финансовые операции из файлов, фильтровать транзакции по категориям, суммам и датам, рассчитывать общий доход, расходы и баланс. Результаты обработки можно сохранять в JSON-файл.

Приложение предназначено для пользователей, которым необходимо отслеживать личные финансы и анализировать структуру расходов.

### 2.2. Какие данные обрабатываются

| Поле | Тип | Описание |
|---|---|---|
| `amount` | `float` | Сумма финансовой операции |
| `category` | `str` | Категория операции |
| `date` | `str` | Дата операции |
| `type` | `str` | Тип операции: доход или расход |

Форматы входных файлов: `.json`.

Обоснование выбора форматов: Данные о финансовых транзакциях содержат несколько разнотипных полей: дату, категорию, сумму и тип операции. Поэтому выбран формат JSON, который позволяет удобно хранить структурированные данные и обрабатывать их с помощью Python.

### 2.3. Пример входных данных

```json
[
    {
        "amount": 50000.0,
        "category": "зарплата",
        "date": "2026-11-05",
        "type": "income"
    },
    {
        "amount": 15000.0,
        "category": "аренда",
        "date": "2026-11-06",
        "type": "expense"
    },
    {
        "amount": 3500.0,
        "category": "продукты",
        "date": "2026-11-10",
        "type": "expense"
    }
]
```

---

## 3. Архитектура проекта

### 3.1. Структура каталогов

```text
finance-tracker-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── data/
│   ├── input.json
│   ├── output.json
│   └── app.log
├── src/
│   └── finance_tracker/
│       ├── __init__.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       ├── pipeline/
│       │   ├── __init__.py
│       │   └── processor.py
│       └── logger.py
├── tests/
│   ├── __init__.py
│   ├── test_factories.py
│   ├── test_analyzer.py
│   └── test_pipeline.py
└── examples/
    └── demo_usage.sh
```

### 3.2. Описание модулей

| Модуль | Назначение |
|---|---|
| `factories/` | Фабрики-замыкания для фильтрации финансовых операций |
| `decorators/` | Декораторы логирования, подсчёта вызовов и измерения времени |
| `analyzers/` | Класс `FinanceTracker` для хранения и анализа транзакций |
| `pipeline/` | Последовательная обработка, фильтрация и сохранение данных |
| `logger.py` | Настройка системы логирования |
| `main.py` | Консольный интерфейс и запуск приложения |
| `tests/` | Автоматические тесты |
| `examples/` | Демонстрационный сценарий работы программы |

### 3.3. Реализованные компоненты

**Фабрики-замыкания:**

- `create_category_filter(category)` — фильтрация по категории.
- `create_amount_filter(min_amount)` — фильтрация по минимальной сумме.
- `create_date_range_filter(start, end)` — фильтрация по диапазону дат.
- `create_pipeline(filters)` — создание конвейера последовательной фильтрации.

**Декораторы:**

- `@log_calls` — запись информации о вызовах функций.
- `@count_calls` — подсчёт количества вызовов.
- `@measure_time` — измерение времени выполнения функции.

**Альтернативные конструкторы класса `FinanceTracker`:**

- `FinanceTracker.from_json(path)` — создание объекта из JSON-файла.
- `FinanceTracker.from_csv(path)` — создание объекта из CSV-файла.

**Магические методы:**

- `__len__` — получение количества транзакций.
- `__str__` — строковое представление объекта.
- `__call__` — получение транзакций с фильтрацией по типу.
- `__iter__` — возможность перебора транзакций.

### 3.4. Аргументы CLI

| Аргумент | Короткий | Тип | Назначение |
|---|:---:|---|---|
| `--input` | `-i` | `str` | Путь к входному файлу |
| `--output` | `-o` | `str` | Путь к выходному файлу |
| `--mode` | — | `str` | Режим работы программы |
| `--category` | — | `str` | Фильтрация по категории |
| `--min-amount` | — | `float` | Фильтрация по минимальной сумме |
| `--start` | — | `str` | Начальная дата |
| `--end` | — | `str` | Конечная дата |
| `--verbose` | `-v` | флаг | Подробное логирование |
| `--help` | `-h` | флаг | Справка по аргументам |

Реализованы три режима работы:

- `process` — обработка и сохранение отфильтрованных данных.
- `analyze` — анализ доходов, расходов и баланса.
- `stats` — вывод общей статистики и расходов по категориям.

---

## 4. Результаты тестирования

### 4.1. Сводка тестов

По результатам предыдущего запуска тестирования:

| Показатель | Значение |
|---|:---:|
| Всего тестов | 25 |
| Пройдено | 25 |
| Провалено | 0 |
| Покрытие кода | 99% |

Перед сдачей необходимо повторно запустить тесты и обновить показатели, если они изменились.

### 4.2. Вывод запуска тестов

Команда запуска:

```bash
python -m pytest tests/ -v
```

```text
collected 25 items                                                                                          

tests/test_analyzer.py::test_total_income PASSED                                                      [  4%]
tests/test_analyzer.py::test_total_expense PASSED                                                     [  8%]
tests/test_analyzer.py::test_balance PASSED                                                           [ 12%]
tests/test_analyzer.py::test_expenses_by_category PASSED                                              [ 16%]
tests/test_analyzer.py::test_average_expense PASSED                                                   [ 20%]
tests/test_analyzer.py::test_len PASSED                                                               [ 24%]
tests/test_analyzer.py::test_str PASSED                                                               [ 28%]
tests/test_analyzer.py::test_call PASSED                                                              [ 32%]
tests/test_analyzer.py::test_iter PASSED                                                              [ 36%]
tests/test_analyzer.py::test_log_calls PASSED                                                         [ 40%]
tests/test_analyzer.py::test_count_calls PASSED                                                       [ 44%]
tests/test_analyzer.py::test_measure_time PASSED                                                      [ 48%]
tests/test_factories.py::test_category_filter PASSED                                                  [ 52%]
tests/test_factories.py::test_category_filter_false PASSED                                            [ 56%]
tests/test_factories.py::test_amount_filter PASSED                                                    [ 60%]
tests/test_factories.py::test_amount_filter_false PASSED                                              [ 64%]
tests/test_factories.py::test_date_range_filter PASSED                                                [ 68%]
tests/test_factories.py::test_date_range_filter_false PASSED                                          [ 72%]
tests/test_factories.py::test_pipeline PASSED                                                         [ 76%]
tests/test_pipeline.py::test_load_json PASSED                                                         [ 80%]
tests/test_pipeline.py::test_load_csv PASSED                                                          [ 84%]
tests/test_pipeline.py::test_pipeline_filter PASSED                                                   [ 88%]
tests/test_pipeline.py::test_calculate_totals PASSED                                                  [ 92%]
tests/test_pipeline.py::test_save_result PASSED                                                       [ 96%]
tests/test_pipeline.py::test_setup_logging PASSED                                                     [100%]

============================================ 25 passed in 0.14s ============================================
```

### 4.3. Отчёт о покрытии кода

Команды:

```bash
coverage run -m pytest tests/ -v
coverage report
```

Ранее полученный результат покрытия — 99%.

```text
Name                                            Stmts   Miss  Cover
-------------------------------------------------------------------
src\finance_tracker\__init__.py                     5      0   100%
src\finance_tracker\analyzers\__init__.py           2      0   100%
src\finance_tracker\analyzers\analyzer.py          55      2    96%
src\finance_tracker\decorators\__init__.py          2      0   100%
src\finance_tracker\decorators\tools.py            27      0   100%
src\finance_tracker\factories\__init__.py           2      0   100%
src\finance_tracker\factories\transformers.py      20      0   100%
src\finance_tracker\logger.py                      19      0   100%
src\finance_tracker\pipeline\__init__.py            2      0   100%
src\finance_tracker\pipeline\processor.py          26      0   100%
tests\__init__.py                                   0      0   100%
tests\test_analyzer.py                             59      0   100%
tests\test_factories.py                            34      0   100%
tests\test_pipeline.py                             53      0   100%
-------------------------------------------------------------------
TOTAL                                             306      2    99%
```

### 4.4. Что покрывают тесты

| Модуль |                 Количество тестов                  | Что проверяется                                          |
|---|:--------------------------------------------------:|----------------------------------------------------------|
| Фабрики |                         7                          | Фильтрация по категории, сумме и датам, работа конвейера |
| Декораторы |                         3                          | Логирование, подсчёт вызовов, измерение времени          |
| Класс-анализатор |                         9                          | Доходы, расходы, баланс, категории, магические методы    |
| Конвейер |                         6                          | Фильтрация, расчёт итогов, сохранение данных             |
| Граничные случаи | 3 |   Пустой список транзакций и отсутствие расходов         |

---

## 5. Результаты профилирования

### 5.1. Профилирование через `cProfile`

Команда запуска:

```bash
python -m cProfile -s cumulative main.py --mode stats
```

Топ-5 функций по времени выполнения:

| Функция | Вызовов | Общее время (сек) |
|---|---:|---:|
| `nt.stat` | 188 | 0.013 |
| `marshal.loads` | 29 | 0.003 |
| `_path_join` | 478 | 0.003 |
| `_io.open_code` | 29 | 0.002 |
| `__build_class__` | 29 | 0.002 |

### 5.2. Профилирование через `timeit`

| Функция | 1000 вызовов (сек) | Один вызов (мкс) |
|---|---:|---:|
| `total_expense()` | 0.0664 | 66.4 |
| `create_category_filter()` | 0.0582 | 58.2 |
| `create_amount_filter()` | 0.0605 | 60.5 |

### 5.3. Сравнение режимов работы

| Режим | Время выполнения (сек) |
|---|---:|
| `process` | 0.1483 |
| `analyze` | 0.1179 |
| `stats` | 0.1198 |

### 5.4. Узкое место и рекомендации по оптимизации

**Найденное узкое место:**

По результатам профилирования наибольшее накопленное время занимают служебные функции загрузки модулей Python: `_find_and_load` (0.044 сек), `_find_and_load_unlocked` (0.044 сек) и `_load_unlocked` (0.040 сек). Они отвечают за поиск, загрузку и подключение импортируемых модулей при запуске программы. Это связано с первоначальной инициализацией приложения и загрузкой необходимых библиотек.

**Рекомендации по оптимизации:**

Для уменьшения времени запуска можно сократить количество импортируемых модулей и перенести импорты, используемые только в отдельных режимах, непосредственно в соответствующие функции. Также можно рассмотреть объединение часто используемых операций в общие модули.

---

## 6. Выводы

### 6.1. Что удалось

- Разработана консольная утилита для учёта личных финансов.
- Реализованы четыре фабрики-замыкания для фильтрации транзакций.
- Созданы декораторы для логирования, подсчёта вызовов и измерения времени.
- Реализован класс `FinanceTracker` с альтернативными конструкторами и магическими методами.
- Создан конвейер обработки финансовых операций.
- Реализованы три режима работы CLI.
- Настроено логирование в консоль и файл.
- Разработаны автоматические тесты и проведено профилирование.

### 6.2. Что не удалось / возникшие трудности

- Возникли трудности с настройкой импортов при разделении проекта на отдельные модули и пакеты.
- При профилировании потребовалось разобраться с результатами `cProfile` и `timeit`, чтобы правильно определить наиболее затратные операции.

### 6.3. Что можно улучшить в будущем

- Добавить возможность загружать транзакции из CSV-файлов непосредственно через командную строку.
- Реализовать построение графиков доходов и расходов по месяцам.
- Добавить экспорт финансовой статистики в отдельный CSV-файл.

---

## Приложение А. Примеры запуска

```bash
python main.py --mode stats
python main.py --mode analyze
python main.py --mode process
python main.py --mode stats --category продукты
python main.py --mode stats --min-amount 500
python main.py --mode stats --verbose
```

## Приложение Б. Пример содержимого `data/app.log`

```text
2026-12-16 17:38:21,672 - INFO - Вызвана функция: wrapper
2026-12-16 17:38:21,674 - INFO - Всего транзакций: 8
2026-12-16 17:38:21,674 - INFO - Общий доход: 60000.00
2026-12-16 17:38:21,674 - INFO - Общий расход: 28000.00
2026-12-16 17:38:21,675 - INFO - Баланс: 32000.00
2026-12-16 17:38:21,675 - INFO - Расходы по категориям: {'аренда': 15000.0, 'продукты': 6000.0, 'транспорт': 2000.0, 'развлечения': 5000.0}
2026-12-16 17:38:21,675 - INFO - Средний расход: 4666.67
2026-12-16 18:02:36,377 - INFO - Вызвана функция: wrapper
2026-12-16 18:02:36,378 - INFO - Результат сохранён в data/output.json
```

## Приложение В. История коммитов

Команда для получения истории:

```bash
git log --graph --oneline --all
```
```text
*   54bd7d7 (HEAD -> main) merge: integrate test data feature
|\  
| * e6d75f6 (feature/tests) test: add sample transaction dataset
|/  
*   fd3c065 merge: integrate finance analysis feature
|\  
| * c9ef8c4 (feature/finance-analysis)  feat: add decorators and processing pipeline
| * 038a140 feat: add finance analysis and filters
* | e402a7c docs: add project documentation and examples
* | fab3e62 test: add project test suite
* | 5cc0633  feat: add decorators and processing pipeline
* | ac9b265 feat: add finance analysis and filters
|/  
* 05811f4 feat: add application entry point and logging
 \ 
  * f0a2b64 chore: add project configuration
* 1305576 (backup/finance-anlysis) docs: add project development description
* 4f830e3 (backup/tests) feat: add initial finance tracker project
```
---

*Отчёт подготовлен в рамках итогового проекта курса «Программирование на Python».*