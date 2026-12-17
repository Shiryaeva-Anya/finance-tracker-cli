"""Тесты для анализа финансов."""

import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

import logging

from finance_tracker.decorators.tools import (
    log_calls,
    count_calls,
    measure_time
)

from finance_tracker.analyzers.analyzer import FinanceTracker

transactions = [
    {
        "amount": 50000.0,
        "category": "зарплата",
        "date": "2026-11-05",
        "type": "income"
    },
    {
        "amount": 3500.0,
        "category": "продукты",
        "date": "2026-11-10",
        "type": "expense"
    },
    {
        "amount": 1200.0,
        "category": "транспорт",
        "date": "2026-11-12",
        "type": "expense"
    }
]

def test_total_income():
    tracker = FinanceTracker(transactions)

    assert tracker.total_income() == 50000.0

def test_total_expense():
    tracker = FinanceTracker(transactions)

    assert tracker.total_expense() == 4700.0

def test_balance():
    tracker = FinanceTracker(transactions)

    assert tracker.balance() == 45300.0

def test_expenses_by_category():
    tracker = FinanceTracker(transactions)

    result = tracker.expenses_by_category()

    assert result == {
        "продукты": 3500.0,
        "транспорт": 1200.0
    }

def test_average_expense():
    tracker = FinanceTracker(transactions)

    assert tracker.average_expense() == 2350.0

def test_len():
    tracker = FinanceTracker(transactions)

    assert len(tracker) == 3

def test_str():
    tracker = FinanceTracker(transactions)

    assert str(tracker) == "Количество транзакций: 3"

def test_call():
    tracker = FinanceTracker(transactions)

    assert len(tracker("expense")) == 2

def test_iter():
    tracker = FinanceTracker(transactions)

    result = list(tracker)

    assert len(result) == 3

def test_log_calls(caplog):
    @log_calls
    def example():
        return "Готово"

    with caplog.at_level(logging.INFO):
        result = example()

    assert result == "Готово"
    assert "Вызвана функция: example" in caplog.text

def test_count_calls():
    @count_calls
    def example():
        return 10

    assert example() == 10
    assert example() == 10
    assert example.calls == 2

def test_measure_time(caplog):
    @measure_time
    def example():
        return 5

    with caplog.at_level(logging.INFO):
        result = example()

    assert result == 5
    assert "Время выполнения example" in caplog.text