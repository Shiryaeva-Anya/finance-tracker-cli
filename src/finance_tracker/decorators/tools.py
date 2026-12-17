"""Декораторы для работы финансового трекера."""

import logging
import time
from functools import wraps

logger = logging.getLogger("finance_tracker")

def log_calls(func):
    """Записывает информацию о вызове функции."""

    func
    def wrapper(*args, **kwargs):
        logger.info("Вызвана функция: %s", func.__name__)
        return func(*args, **kwargs)

    return wrapper

def count_calls(func):
    """Подсчитывает количество вызовов функции."""

    func
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        logger.debug(
            "Функция %s вызвана %s раз",
            func.__name__,
            wrapper.calls
        )
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper

def measure_time(func):
    """Измеряет время выполнения функции."""

    func
    def wrapper(*args, **kwargs):
        start_time = time.time()

        result = func(*args, **kwargs)

        end_time = time.time()

        logger.info(
            "Время выполнения %s: %.6f секунд",
            func.__name__,
            end_time - start_time
        )

        return result

    return wrapper