# -*- coding: utf-8 -*-
"""
Три задачи варианта 5.

Задача 1. Генератор городов по циклу (1 000 000 наименований).
Задача 2. Генератор кортежей длины n из случайных чисел в [a; b];
          на его основе — двумерная коллекция 20x20.
Задача 3. Прямоугольная таблица из 3 столбцов через zip.
"""
from __future__ import annotations

import itertools
import random
from typing import Iterator

from exceptions import EmptyInputError, InvalidInputError

# ---------------------------------------------------------------- Задача 1
CITIES = ["Москва", "Ульяновск", "Самара", "Уфа", "Омск", "Тула"]

def cities_cycle_generator(cities: list[str] | None = None) -> Iterator[str]:
    """
    Бесконечный генератор городов по циклу.

    Дойдя до конца списка, возвращается в начало. Использует itertools.cycle,
    который хранит только исходный список и текущую позицию — память O(len(cities)),
    а не O(N) для миллиона элементов.

    :param cities: список городов (по умолчанию CITIES)
    :raises EmptyInputError: если список пуст
    """
    if cities is None:
        cities = CITIES
    if not cities:
        raise EmptyInputError("Список городов пуст")
    yield from itertools.cycle(cities)

def take_first(iterator: Iterator, n: int) -> list:
    """
    Извлекает первые n элементов из итератора.

    :raises InvalidInputError: если n < 0
    """
    if n < 0:
        raise InvalidInputError("n", "Количество не может быть отрицательным")
    return list(itertools.islice(iterator, n))

# ---------------------------------------------------------------- Задача 2
def random_tuples_generator(n: int, a: int, b: int) -> Iterator[tuple[int, ...]]:
    """
    Бесконечный генератор кортежей длины n из случайных целых в [a; b].

    :param n: длина кортежа
    :param a: нижняя граница (включительно)
    :param b: верхняя граница (включительно)
    :raises InvalidInputError: если n <= 0 или a > b
    """
    if n <= 0:
        raise InvalidInputError("n", "Длина кортежа должна быть > 0")
    if a > b:
        raise InvalidInputError("range", "a не может быть больше b")

    while True:
        yield tuple(random.randint(a, b) for _ in range(n))

def build_matrix(rows: int, cols: int, a: int, b: int) -> list[tuple[int, ...]]:
    """
    Строит двумерную коллекцию 20x20 (по умолчанию) из случайных чисел.

    Логика: генератор выдаёт кортежи длины cols; берём rows таких кортежей —
    получаем матрицу rows x cols, где каждая строка — кортеж чисел.
    Это соответствует требованию «двумерная коллекция 20x20 элементов,
    состоящая из случайных чисел в диапазоне [-5; 5]»: 20 строк по 20 чисел.

    :param rows: число строк (по ТЗ — 20)
    :param cols: число столбцов / длина кортежа (по ТЗ — 20)
    :param a: нижняя граница
    :param b: верхняя граница
    :raises InvalidInputError: если rows <= 0 или cols <= 0 или a > b
    """
    if rows <= 0:
        raise InvalidInputError("rows", "Число строк должно быть > 0")
    if cols <= 0:
        raise InvalidInputError("cols", "Число столбцов должно быть > 0")
    if a > b:
        raise InvalidInputError("range", "a не может быть больше b")

    gen = random_tuples_generator(cols, a, b)
    # Генератор списков: берём ровно rows кортежей
    return [next(gen) for _ in range(rows)]

# ---------------------------------------------------------------- Задача 3
def words_to_table(text: str) -> list[tuple[str, str, str]]:
    """
    Преобразует строку слов в таблицу из 3 столбцов через zip.

    Лишнее слово (если количество не кратно 3) отбрасывается автоматически:
    zip останавливается на самой короткой последовательности.

    :param text: строка слов через пробел
    :raises EmptyInputError: если строка пуста или состоит из пробелов
    """
    words = text.split()
    if not words:
        raise EmptyInputError("Строка не содержит слов")

    # Итератор по трём "полосам": words[0::3], words[1::3], words[2::3]
    # zip(*[iter(words)]*3) — альтернативный вариант, но он менее читаем.
    return list(zip(words[0::3], words[1::3], words[2::3]))

def format_table(table: list[tuple[str, str, str]]) -> str:
    """Форматирует таблицу в строку для вывода."""
    return "\n".join(" ".join(row) for row in table)
