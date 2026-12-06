# -*- coding: utf-8 -*-
"""
Бенчмарк Well-done: однопоточная vs параллельная генерация кортежей.

ВАЖНО про Python и многопоточность:
    В CPython есть GIL (Global Interpreter Lock), поэтому threading НЕ даёт
    ускорения для CPU-bound задач (а генерация случайных чисел — именно CPU-bound).
    Для честного параллелизма используется multiprocessing / ProcessPoolExecutor:
    каждый процесс имеет свой интерпретатор и свой GIL, поэтому на многоядерных
    машинах получаем реальное ускорение.

Здесь сравниваем:
    - последовательная генерация total кортежей в одном процессе;
    - параллельная генерация через ProcessPoolExecutor с N процессами.
"""
from __future__ import annotations

import random
import time
from concurrent.futures import ProcessPoolExecutor

from exceptions import InvalidInputError

def _generate_chunk(args: tuple[int, int, int, int]) -> list[tuple[int, ...]]:
    """
    Генерирует chunk_size кортежей длины n из случайных чисел [a; b].
    Возвращает список кортежей (используется как задача для пула процессов).
    """
    chunk_size, n, a, b = args
    return [tuple(random.randint(a, b) for _ in range(n)) for _ in range(chunk_size)]

def run_sequential(total: int, n: int, a: int, b: int) -> tuple[list[tuple[int, ...]], float]:
    """
    Последовательная генерация total кортежей длины n.

    Возвращает (результат, время_в_секундах).
    """
    if total <= 0:
        raise InvalidInputError("total", "Количество должно быть > 0")
    if n <= 0:
        raise InvalidInputError("n", "Длина кортежа должна быть > 0")
    if a > b:
        raise InvalidInputError("range", "a не может быть больше b")

    start = time.perf_counter()
    result = _generate_chunk((total, n, a, b))
    elapsed = time.perf_counter() - start
    return result, elapsed

def run_parallel(total: int, n: int, a: int, b: int,
                 workers: int | None = None) -> tuple[list[tuple[int, ...]], float]:
    """
    Параллельная генерация total кортежей через ProcessPoolExecutor.

    Делит total на workers частей, каждая часть генерируется в своём процессе.
    Возвращает (объединённый результат, время_в_секундах).

    :param workers: число процессов (по умолчанию = os.cpu_count())
    """
    import os
    if total <= 0:
        raise InvalidInputError("total", "Количество должно быть > 0")
    if n <= 0:
        raise InvalidInputError("n", "Длина кортежа должна быть > 0")
    if a > b:
        raise InvalidInputError("range", "a не может быть больше b")

    if workers is None:
        workers = os.cpu_count() or 2
    if workers < 1:
        raise InvalidInputError("workers", "Число процессов должно быть >= 1")

    # Разбиваем общее количество на примерно равные части
    chunk_sizes = [total // workers] * workers
    for i in range(total % workers):
        chunk_sizes[i] += 1

    tasks = [(size, n, a, b) for size in chunk_sizes if size > 0]

    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(_generate_chunk, tasks))
    elapsed = time.perf_counter() - start

    merged: list[tuple[int, ...]] = []
    for chunk in results:
        merged.extend(chunk)
    return merged, elapsed

def compare(total: int = 200_000, n: int = 20, a: int = -5, b: int = 5,
            workers: int | None = None) -> dict:
    """
    Запускает оба режима и возвращает словарь с результатами.

    Возвращает:
        {
            'total': total,
            'n': n,
            'range': (a, b),
            'workers': workers,
            'sequential_time': float,
            'parallel_time': float,
            'speedup': float,
            'same_result': bool,   # совпадает ли количество кортежей
        }
    """
    seq_result, seq_time = run_sequential(total, n, a, b)
    par_result, par_time = run_parallel(total, n, a, b, workers=workers)

    speedup = seq_time / par_time if par_time > 0 else 0.0
    same = len(seq_result) == len(par_result) == total

    return {
        "total": total,
        "n": n,
        "range": (a, b),
        "workers": workers,
        "sequential_time": seq_time,
        "parallel_time": par_time,
        "speedup": speedup,
        "same_result": same,
    }
