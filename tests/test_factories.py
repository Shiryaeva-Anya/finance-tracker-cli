"""Тесты для фабрик фильтров."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from finance_tracker.factories.transformers import (
    create_category_filter,
    create_amount_filter,
    create_date_range_filter,
    create_pipeline
)

def test_category_filter():
    filter_func = create_category_filter("продукты")

    transaction = {
        "amount": 1000,
        "category": "продукты",
        "date": "2026-11-10",
        "type": "expense"
    }

    assert filter_func(transaction) is True

def test_category_filter_false():
    filter_func = create_category_filter("продукты")

    transaction = {
        "amount": 1000,
        "category": "транспорт",
        "date": "2026-11-10",
        "type": "expense"
    }

    assert filter_func(transaction) is False

def test_amount_filter():
    filter_func = create_amount_filter(2000)

    transaction = {
        "amount": 3000,
        "category": "продукты",
        "date": "2026-11-10",
        "type": "expense"
    }

    assert filter_func(transaction) is True

def test_amount_filter_false():
    filter_func = create_amount_filter(2000)

    transaction = {
        "amount": 1000,
        "category": "продукты",
        "date": "2026-11-10",
        "type": "expense"
    }

    assert filter_func(transaction) is False

def test_date_range_filter():
    filter_func = create_date_range_filter(
        "2026-11-01",
        "2026-11-30"
    )

    transaction = {
        "amount": 1000,
        "category": "продукты",
        "date": "2026-11-10",
        "type": "expense"
    }

    assert filter_func(transaction) is True

def test_date_range_filter_false():
    filter_func = create_date_range_filter(
        "2026-11-01",
        "2026-11-15"
    )

    transaction = {
        "amount": 1000,
        "category": "продукты",
        "date": "2026-11-20",
        "type": "expense"
    }

    assert filter_func(transaction) is False

def test_pipeline():
    transactions = [
        {"amount": 3000, "category": "продукты", "date": "2026-11-10", "type": "expense"},
        {"amount": 1000, "category": "транспорт", "date": "2026-11-12", "type": "expense"}
    ]

    pipeline = create_pipeline([
        create_category_filter("продукты"),
        create_amount_filter(2000)
    ])

    result = pipeline(transactions)

    assert len(result) == 1
    assert result[0]["category"] == "продукты"