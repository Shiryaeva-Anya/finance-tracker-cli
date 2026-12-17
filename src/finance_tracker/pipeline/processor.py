"""Конвейер обработки финансовых транзакций."""

import json
from pathlib import Path

class FinancePipeline:
    """Класс для последовательной обработки транзакций."""

    def __init__(self, transactions):
        self.transactions = transactions
        self.filters = []

    def add_filter(self, filter_func):
        """Добавляет фильтр в конвейер."""
        self.filters.append(filter_func)

    def process(self):
        """Выполняет все фильтры."""
        result = self.transactions

        for filter_func in self.filters:
            result = [
                item for item in result
                if filter_func(item)
            ]

        return result

    def calculate_totals(self):
        """Подсчитывает доходы, расходы и баланс."""
        income = 0
        expense = 0

        for item in self.process():
            if item["type"] == "income":
                income += item["amount"]
            elif item["type"] == "expense":
                expense += item["amount"]

        return {
            "income": income,
            "expense": expense,
            "balance": income - expense
        }

    def save(self, path):
        """Сохраняет результат обработки в JSON."""
        file_path = Path(path)

        with file_path.open("w", encoding="utf-8") as file:
            json.dump(
                self.process(),
                file,
                ensure_ascii=False,
                indent=4
            )