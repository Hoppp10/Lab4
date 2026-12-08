# -*- coding: utf-8 -*-
"""Тесты бенчмарка: параллельная и последовательная версии дают одинаковый объём."""
import pytest

from benchmark import compare, run_parallel, run_sequential
from exceptions import InvalidInputError

def test_sequential_count():
    result, elapsed = run_sequential(total=1000, n=5, a=0, b=10)
    assert len(result) == 1000
    assert elapsed >= 0
    for t in result[:10]:
        assert len(t) == 5
        assert all(0 <= x <= 10 for x in t)

def test_parallel_count():
    result, elapsed = run_parallel(total=1000, n=5, a=0, b=10, workers=2)
    assert len(result) == 1000
    assert elapsed >= 0
    for t in result[:10]:
        assert len(t) == 5
        assert all(0 <= x <= 10 for x in t)

def test_compare_sizes_match():
    stats = compare(total=500, n=3, a=-5, b=5, workers=2)
    assert stats["same_result"] is True
    assert stats["total"] == 500
    assert stats["sequential_time"] > 0
    assert stats["parallel_time"] > 0

def test_sequential_invalid_total():
    with pytest.raises(InvalidInputError):
        run_sequential(total=0, n=5, a=0, b=10)

def test_parallel_invalid_range():
    with pytest.raises(InvalidInputError):
        run_parallel(total=100, n=5, a=10, b=0)
