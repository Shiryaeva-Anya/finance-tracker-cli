"""Фабрики фильтров для финансовых транзакций."""

def create_category_filter(category):
    """Создаёт фильтр по категории."""

    def filter_by_category(transaction):
        return transaction["category"] == category

    return filter_by_category

def create_amount_filter(min_amount):
    """Создаёт фильтр по минимальной сумме."""

    def filter_by_amount(transaction):
        return transaction["amount"] >= min_amount

    return filter_by_amount

def create_date_range_filter(start, end):
    """Создаёт фильтр по диапазону дат."""

    def filter_by_date(transaction):
        return start <= transaction["date"] <= end

    return filter_by_date

def create_pipeline(filters):
    """Создаёт конвейер из нескольких фильтров."""

    def apply_filters(transactions):
        result = []

        for transaction in transactions:
            if all(filter_func(transaction) for filter_func in filters):
                result.append(transaction)

        return result

    return apply_filters