"""Главный файл финансового трекера."""

import argparse
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from finance_tracker import (
    FinanceTracker,
    FinancePipeline,
    create_category_filter,
    create_amount_filter,
    create_date_range_filter,
    log_calls,
    count_calls
)

from finance_tracker.logger import setup_logging
from finance_tracker.decorators.tools import measure_time

logger = logging.getLogger("finance_tracker")

def create_parser():
    """Создаёт настройки командной строки."""

    parser = argparse.ArgumentParser(
        description="Трекер личных финансов"
    )

    parser.add_argument(
        "-i", "--input",
        default="data/input.json",
        help="Путь к файлу с транзакциями"
    )

    parser.add_argument(
        "-o", "--output",
        default="data/output.json",
        help="Путь для сохранения результата"
    )

    parser.add_argument(
        "--mode",
        choices=["process", "analyze", "stats"],
        default="stats",
        help="Режим работы программы"
    )

    parser.add_argument("--category", help="Категория")
    parser.add_argument("--min-amount", type=float)
    parser.add_argument("--start", help="Начальная дата")
    parser.add_argument("--end", help="Конечная дата")
    parser.add_argument("-v", "--verbose", action="store_true")

    return parser

@log_calls
@count_calls
@measure_time
def run_app(args):
    """Запускает выбранный режим работы программы."""

    tracker = FinanceTracker.from_json(args.input)

    pipeline = FinancePipeline(tracker.transactions)

    if args.category:
        pipeline.add_filter(
            create_category_filter(args.category)
        )

    if args.min_amount is not None:
        pipeline.add_filter(
            create_amount_filter(args.min_amount)
        )

    if args.start and args.end:
        pipeline.add_filter(
            create_date_range_filter(args.start, args.end)
        )

    result = pipeline.process()

    if args.mode == "process":
        pipeline.save(args.output)
        logger.info("Результат сохранён в %s", args.output)
        logger.info("Найдено транзакций: %s", len(result))

    elif args.mode == "analyze":
        filtered_tracker = FinanceTracker(result)
        logger.info("Доходы: %.2f", filtered_tracker.total_income())
        logger.info("Расходы: %.2f", filtered_tracker.total_expense())
        logger.info("Баланс: %.2f", filtered_tracker.balance())

    elif args.mode == "stats":
        logger.info("Всего транзакций: %s", len(result))
        filtered_tracker = FinanceTracker(result)
        logger.info("Общий доход: %.2f", filtered_tracker.total_income())
        logger.info("Общий расход: %.2f", filtered_tracker.total_expense())
        logger.info("Баланс: %.2f", filtered_tracker.balance())

        logger.info(
            "Расходы по категориям: %s",
            filtered_tracker.expenses_by_category()
        )

        logger.info(
            "Средний расход: %.2f",
            filtered_tracker.average_expense()
        )

def main():
    parser = create_parser()
    args = parser.parse_args()
    setup_logging(args.verbose)

    try:
        run_app(args)

    except FileNotFoundError:
        logger.error("Файл не найден: %s", args.input)
        sys.exit(1)

    except PermissionError:
        logger.error("Нет доступа к файлу")
        sys.exit(1)

    except (ValueError, KeyError) as error:
        logger.error("Ошибка обработки данных: %s", error)
        sys.exit(3)

if __name__ == "__main__":
    main()