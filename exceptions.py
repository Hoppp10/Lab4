# -*- coding: utf-8 -*-
"""Собственные исключения приложения Lab4."""

class Lab4Error(Exception):
    """Базовое исключение приложения."""

class InvalidInputError(Lab4Error):
    """Некорректные входные данные."""

    def __init__(self, field: str, message: str) -> None:
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")

class EmptyInputError(Lab4Error):
    """Пустой ввод."""

    def __init__(self, message: str = "Пустой ввод") -> None:
        super().__init__(message)

class GeneratorError(Lab4Error):
    """Ошибка при работе генератора."""
