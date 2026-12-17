#!/bin/bash

# Демонстрация работы трекера личных финансов

echo "=================================="
echo "      ТРЕКЕР ЛИЧНЫХ ФИНАНСОВ"
echo "=================================="

echo ""
echo "1. Общая статистика"
python main.py --mode stats

echo ""
echo "2. Анализ доходов и расходов"
python main.py --mode analyze

echo ""
echo "3. Фильтрация по категории"
python main.py --mode stats --category продукты

echo ""
echo "4. Фильтрация по минимальной сумме"
python main.py --mode stats --min-amount 2000

echo ""
echo "5. Фильтрация по датам"
python main.py --mode stats --start 2026-11-01 --end 2026-11-30

echo ""
echo "6. Обработка и сохранение результата"
python main.py --mode process --output data/output.json

echo ""
echo "7. Подробное логирование"
python main.py --mode stats --verbose

echo ""
echo "=================================="
echo "       ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА"
echo "=================================="