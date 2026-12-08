# -*- coding: utf-8 -*-
"""Общие фикстуры pytest."""
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

@pytest.fixture(autouse=True)
def seed_random():
    """Фиксируем seed, чтобы тесты были детерминированными."""
    import random
    random.seed(42)
    yield
    random.seed()  # сбрасываем
