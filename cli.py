# -*- coding: utf-8 -*-
"""
Консольный демо-режим для быстрой проверки всех задач без GUI.
Запуск: python cli.py
"""
from __future__ import annotations

from tasks import (
    build_matrix,
    cities_cycle_generator,
    format_table,
    take_first,
    words_to_table,
)
from benchmark import compare

def demo_task1() -> None:
    print("=" * 60)
    print("Задача 1. Генератор городов по циклу (первые 20)")
    print("=" * 60)
    gen = cities_cycle_generator()
    for i, city in enumerate(take_first(gen, 20), 1):
        print(f"{i:2d}. {city}")
    print()

def demo_task2() -> None:
    print("=" * 60)
    print("Задача 2. Двумерная матрица 20x20 случайных чисел [-5; 5]")
    print("=" * 60)
    matrix = build_matrix(rows=20, cols=20, a=-5, b=5)
    for row in matrix:
        print(" ".join(f"{x:3d}" for x in row))
    print()

def demo_task3() -> None:
    print("=" * 60)
    print("Задача 3. Таблица из 3 столбцов через zip")
    print("=" * 60)
    text = "один два три четыре пять шесть семь восемь"
    table = words_to_table(text)
    print(f"Исходная строка: {text}")
    print("Результат:")
    print(format_table(table))
    print()

def demo_benchmark() -> None:
    print("=" * 60)
    print("Well-done. Бенчмарк: однопоточно vs ProcessPoolExecutor")
    print("=" * 60)
    stats = compare(total=100_000, n=20, a=-5, b=5)
    print(f"Всего кортежей: {stats['total']}")
    print(f"Длина кортежа: {stats['n']}")
    print(f"Диапазон: {stats['range']}")
    print(f"Процессов: {stats['workers'] or 'auto'}")
    print(f"Последовательно: {stats['sequential_time']:.3f} с")
    print(f"Параллельно:     {stats['parallel_time']:.3f} с")
    print(f"Ускорение:       {stats['speedup']:.2f}x")
    print(f"Результаты совпадают по размеру: {stats['same_result']}")
    print()

def main() -> None:
    demo_task1()
    demo_task2()
    demo_task3()
    demo_benchmark()

if __name__ == "__main__":
    main()
