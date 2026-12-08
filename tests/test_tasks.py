# -*- coding: utf-8 -*-
"""Тесты трёх задач варианта 5."""
import pytest

from exceptions import EmptyInputError, InvalidInputError
from tasks import (
    CITIES,
    build_matrix,
    cities_cycle_generator,
    format_table,
    random_tuples_generator,
    take_first,
    words_to_table,
)

# ---------------------------------------------------------------- Задача 1
def test_cities_cycle_returns_cities_in_order():
    gen = cities_cycle_generator()
    first_six = take_first(gen, 6)
    assert first_six == CITIES

def test_cities_cycle_repeats():
    gen = cities_cycle_generator()
    first_12 = take_first(gen, 12)
    assert first_12 == CITIES * 2

def test_cities_cycle_twenty():
    gen = cities_cycle_generator()
    items = take_first(gen, 20)
    assert len(items) == 20
    # Первый и 7-й (индекс 6) — снова первый город
    assert items[0] == items[6] == items[12] == items[18]

def test_cities_cycle_empty_raises():
    with pytest.raises(EmptyInputError):
        gen = cities_cycle_generator([])
        next(gen)

def test_take_first_negative_raises():
    gen = cities_cycle_generator()
    with pytest.raises(InvalidInputError):
        take_first(gen, -1)

# ---------------------------------------------------------------- Задача 2
def test_random_tuples_length():
    gen = random_tuples_generator(n=5, a=0, b=10)
    for _ in range(10):
        t = next(gen)
        assert len(t) == 5
        assert all(0 <= x <= 10 for x in t)

def test_random_tuples_invalid_n():
    with pytest.raises(InvalidInputError):
        gen = random_tuples_generator(n=0, a=0, b=10)
        next(gen)

def test_random_tuples_invalid_range():
    with pytest.raises(InvalidInputError):
        gen = random_tuples_generator(n=3, a=10, b=0)
        next(gen)

def test_build_matrix_shape():
    matrix = build_matrix(rows=20, cols=20, a=-5, b=5)
    assert len(matrix) == 20
    for row in matrix:
        assert len(row) == 20
        assert all(-5 <= x <= 5 for x in row)

def test_build_matrix_invalid_rows():
    with pytest.raises(InvalidInputError):
        build_matrix(rows=0, cols=20, a=-5, b=5)

# ---------------------------------------------------------------- Задача 3
def test_words_to_table_basic():
    table = words_to_table("a b c d e f")
    assert table == [("a", "b", "c"), ("d", "e", "f")]

def test_words_to_table_drops_extra():
    # 7 слов -> 2 полных строки, 1 слово отбрасывается
    table = words_to_table("a b c d e f g")
    assert table == [("a", "b", "c"), ("d", "e", "f")]

def test_words_to_table_empty_raises():
    with pytest.raises(EmptyInputError):
        words_to_table("   ")

def test_format_table():
    table = [("a", "b", "c"), ("d", "e", "f")]
    result = format_table(table)
    assert result == "a b c\nd e f"
