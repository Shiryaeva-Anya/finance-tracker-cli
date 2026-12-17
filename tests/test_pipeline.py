"""Тесты для конвейера обработки финансов."""

import logging
from finance_tracker.logger import setup_logging
import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from finance_tracker.analyzers.analyzer import FinanceTracker
from finance_tracker.pipeline.processor import FinancePipeline
from finance_tracker.factories.transformers import (
    create_category_filter
)

def test_load_json(tmp_path):
    data = [
        {
            "amount": 1000,
            "category": "продукты",
            "date": "2026-11-10",
            "type": "expense"
        }
    ]

    file_path = tmp_path / "transactions.json"

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False)

    tracker = FinanceTracker.from_json(file_path)

    assert len(tracker) == 1

def test_load_csv(tmp_path):
    file_path = tmp_path / "transactions.csv"

    file_path.write_text(
        "amount,category,date,type\n"
        "1000,продукты,2026-11-10,expense\n",
        encoding="utf-8"
    )

    tracker = FinanceTracker.from_csv(file_path)

    assert len(tracker) == 1
    assert tracker.transactions[0]["amount"] == 1000.0

def test_pipeline_filter():
    transactions = [
        {
            "amount": 1000,
            "category": "продукты",
            "date": "2026-11-10",
            "type": "expense"
        },
        {
            "amount": 500,
            "category": "транспорт",
            "date": "2026-11-12",
            "type": "expense"
        }
    ]

    pipeline = FinancePipeline(transactions)
    pipeline.add_filter(create_category_filter("продукты"))

    result = pipeline.process()

    assert len(result) == 1
    assert result[0]["category"] == "продукты"

def test_calculate_totals():
    transactions = [
        {
            "amount": 5000,
            "category": "зарплата",
            "date": "2026-11-05",
            "type": "income"
        },
        {
            "amount": 2000,
            "category": "продукты",
            "date": "2026-11-10",
            "type": "expense"
        }
    ]

    pipeline = FinancePipeline(transactions)

    result = pipeline.calculate_totals()

    assert result == {
        "income": 5000,
        "expense": 2000,
        "balance": 3000
    }

def test_save_result(tmp_path):
    transactions = [
        {
            "amount": 1000,
            "category": "продукты",
            "date": "2026-11-10",
            "type": "expense"
        }
    ]

    pipeline = FinancePipeline(transactions)

    file_path = tmp_path / "output.json"
    pipeline.save(file_path)

    with file_path.open("r", encoding="utf-8") as file:
        result = json.load(file)

    assert len(result) == 1
    assert result[0]["amount"] == 1000

def test_setup_logging(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    logger = setup_logging(verbose=False)

    assert logger.level == logging.INFO
    assert (tmp_path / "data" / "app.log").exists()

    logger = setup_logging(verbose=True)

    assert logger.level == logging.DEBUG

    for handler in logger.handlers:
        handler.close()
        logger.removeHandler(handler)