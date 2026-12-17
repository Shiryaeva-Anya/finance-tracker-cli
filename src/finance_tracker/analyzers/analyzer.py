"""Класс для анализа личных финансов."""

import json
import csv
from pathlib import Path

class FinanceTracker:
    """Класс для хранения и анализа доходов и расходов."""

    def __init__(self, transactions):
        self.__transactions = transactions

    @property
    def transactions(self):
        """Возвращает список транзакций."""
        return self.__transactions

    @classmethod
    def from_json(cls, path):
        """Загружает транзакции из JSON-файла."""
        file_path = Path(path)

        with file_path.open("r", encoding="utf-8") as file:
            transactions = json.load(file)

        return cls(transactions)

    @classmethod
    def from_csv(cls, path):
        """Загружает транзакции из CSV-файла."""
        file_path = Path(path)

        with file_path.open("r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            transactions = []

            for row in reader:
                row["amount"] = float(row["amount"])
                transactions.append(row)

        return cls(transactions)

    def __len__(self):
        """Возвращает количество транзакций."""
        return len(self.__transactions)

    def __str__(self):
        """Возвращает краткую информацию о финансах."""
        return f"Количество транзакций: {len(self)}"

    def __call__(self, transaction_type=None):
        """Возвращает транзакции определённого типа."""
        if transaction_type is None:
            return self.__transactions

        return [
            transaction
            for transaction in self.__transactions
            if transaction["type"] == transaction_type
        ]

    def __iter__(self):
        """Позволяет перебирать транзакции."""
        return iter(self.__transactions)

    def total_income(self):
        """Подсчитывает общий доход."""
        return sum(
            item["amount"]
            for item in self.__transactions
            if item["type"] == "income"
        )

    def total_expense(self):
        """Подсчитывает общий расход."""
        return sum(
            item["amount"]
            for item in self.__transactions
            if item["type"] == "expense"
        )

    def balance(self):
        """Вычисляет текущий баланс."""
        return self.total_income() - self.total_expense()

    def expenses_by_category(self):
        """Подсчитывает расходы по категориям."""
        result = {}

        for item in self.__transactions:
            if item["type"] == "expense":
                category = item["category"]

                if category not in result:
                    result[category] = 0

                result[category] += item["amount"]

        return result

    def average_expense(self):
        """Вычисляет среднюю сумму расхода."""
        expenses = self("expense")

        if not expenses:
            return 0

        return sum(
            item["amount"] for item in expenses
        ) / len(expenses)