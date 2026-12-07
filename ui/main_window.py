# -*- coding: utf-8 -*-
"""Главное окно PySide6 с QTabWidget для трёх задач и бенчмарка."""
from __future__ import annotations

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QTabWidget,
    QLabel, QLineEdit, QSpinBox, QPushButton, QPlainTextEdit,
    QMessageBox, QFormLayout, QGroupBox,
)
from PySide6.QtGui import QAction

from benchmark import compare
from exceptions import Lab4Error
from tasks import (
    build_matrix,
    cities_cycle_generator,
    format_table,
    take_first,
    words_to_table,
)


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Lab4 — Генераторы и встроенные функции Python")
        self.resize(900, 700)
        self._build_menu()
        self._build_ui()

    # ---------------------------------------------------------------- menu
    def _build_menu(self) -> None:
        file_menu = self.menuBar().addMenu("Файл")
        exit_action = QAction("Выход", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        help_menu = self.menuBar().addMenu("Справка")
        about_action = QAction("О программе", self)
        about_action.triggered.connect(self._show_about)
        help_menu.addAction(about_action)

    def _show_about(self) -> None:
        QMessageBox.information(
            self, "О программе",
            "Лабораторная работа №4\n"
            "Генераторы и встроенные функции Python\n"
            "Вариант 5\n\n"
            "PySide6 + pytest + ProcessPoolExecutor",
        )

    # ---------------------------------------------------------------- ui
    def _build_ui(self) -> None:
        self.tabs = QTabWidget()
        self.tabs.addTab(self._build_task1_tab(), "Задача 1")
        self.tabs.addTab(self._build_task2_tab(), "Задача 2")
        self.tabs.addTab(self._build_task3_tab(), "Задача 3")
        self.tabs.addTab(self._build_benchmark_tab(), "Бенчмарк")
        self.setCentralWidget(self.tabs)

    # ---------------------------------------------------------------- tab 1
    def _build_task1_tab(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)

        layout.addWidget(QLabel(
            "Генератор городов по циклу. Список:\n"
            "Москва, Ульяновск, Самара, Уфа, Омск, Тула"
        ))

        h = QHBoxLayout()
        h.addWidget(QLabel("Сколько вывести:"))
        self.t1_count = QSpinBox()
        self.t1_count.setRange(1, 10000)
        self.t1_count.setValue(20)
        self.t1_count.setKeyboardTracking(False)
        h.addWidget(self.t1_count)
        btn = QPushButton("Сгенерировать")
        btn.clicked.connect(self._on_task1)
        h.addWidget(btn)
        h.addStretch()
        layout.addLayout(h)

        self.t1_output = QPlainTextEdit()
        self.t1_output.setReadOnly(True)
        layout.addWidget(self.t1_output)
        return w

    def _on_task1(self) -> None:
        try:
            n = self.t1_count.value()
            gen = cities_cycle_generator()
            items = take_first(gen, n)
            lines = [f"{i:3d}. {city}" for i, city in enumerate(items, 1)]
            self.t1_output.setPlainText("\n".join(lines))
        except Lab4Error as exc:
            QMessageBox.warning(self, "Ошибка", str(exc))

    # ---------------------------------------------------------------- tab 2
    def _build_task2_tab(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.addWidget(QLabel(
            "Генератор кортежей длины n из случайных чисел [a; b].\n"
            "Двумерная матрица 20×20: 20 строк по 20 чисел."
        ))

        form = QFormLayout()
        self.t2_rows = QSpinBox()
        self.t2_rows.setRange(1, 100)
        self.t2_rows.setValue(20)
        self.t2_rows.setKeyboardTracking(False)

        self.t2_cols = QSpinBox()
        self.t2_cols.setRange(1, 100)
        self.t2_cols.setValue(20)
        self.t2_cols.setKeyboardTracking(False)

        self.t2_a = QSpinBox()
        self.t2_a.setRange(-1000, 1000)
        self.t2_a.setValue(-5)
        self.t2_a.setKeyboardTracking(False)

        self.t2_b = QSpinBox()
        self.t2_b.setRange(-1000, 1000)
        self.t2_b.setValue(5)
        self.t2_b.setKeyboardTracking(False)
        
        form.addRow("Строк:", self.t2_rows)
        form.addRow("Столбцов (n):", self.t2_cols)
        form.addRow("a:", self.t2_a)
        form.addRow("b:", self.t2_b)
        layout.addLayout(form)

        btn = QPushButton("Построить матрицу")
        btn.clicked.connect(self._on_task2)
        layout.addWidget(btn)

        self.t2_output = QPlainTextEdit()
        self.t2_output.setReadOnly(True)
        layout.addWidget(self.t2_output)
        return w

    def _on_task2(self) -> None:
        try:
            matrix = build_matrix(
                rows=self.t2_rows.value(),
                cols=self.t2_cols.value(),
                a=self.t2_a.value(),
                b=self.t2_b.value(),
            )
            lines = []
            for row in matrix:
                lines.append(" ".join(f"{x:4d}" for x in row))
            self.t2_output.setPlainText("\n".join(lines))
        except Lab4Error as exc:
            QMessageBox.warning(self, "Ошибка", str(exc))

    # ---------------------------------------------------------------- tab 3
    def _build_task3_tab(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.addWidget(QLabel(
            "Введите слова через пробел. Лишнее слово отбросится "
            "(zip останавливается на самой короткой последовательности)."
        ))

        self.t3_input = QLineEdit()
        self.t3_input.setPlaceholderText("один два три четыре пять шесть семь")
        layout.addWidget(self.t3_input)

        btn = QPushButton("Построить таблицу")
        btn.clicked.connect(self._on_task3)
        layout.addWidget(btn)

        self.t3_output = QPlainTextEdit()
        self.t3_output.setReadOnly(True)
        layout.addWidget(self.t3_output)
        return w

    def _on_task3(self) -> None:
        try:
            text = self.t3_input.text()
            table = words_to_table(text)
            self.t3_output.setPlainText(format_table(table))
        except Lab4Error as exc:
            QMessageBox.warning(self, "Ошибка", str(exc))

    # ---------------------------------------------------------------- tab 4
    def _build_benchmark_tab(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.addWidget(QLabel(
            "Сравнение однопоточной и параллельной (ProcessPoolExecutor) "
            "генерации кортежей случайных чисел.\n\n"
            "Примечание: threading в Python не даёт ускорения для CPU-bound "
            "задач из-за GIL, поэтому используется multiprocessing."
        ))

        form = QFormLayout()
        self.b_total = QSpinBox()
        self.b_total.setRange(1000, 10_000_000)
        self.b_total.setValue(200_000)
        self.b_total.setSingleStep(50_000)
        self.b_total.setKeyboardTracking(False)
        
        self.b_n = QSpinBox()
        self.b_n.setRange(1, 100)
        self.b_n.setValue(20)
        self.b_n.setKeyboardTracking(False)

        self.b_workers = QSpinBox()
        self.b_workers.setRange(1, 32)
        self.b_workers.setValue(4)
        self.b_workers.setKeyboardTracking(False)
        
        form.addRow("Всего кортежей:", self.b_total)
        form.addRow("Длина кортежа (n):", self.b_n)
        form.addRow("Процессов:", self.b_workers)
        layout.addLayout(form)

        btn = QPushButton("Запустить бенчмарк (может занять несколько секунд)")
        btn.clicked.connect(self._on_benchmark)
        layout.addWidget(btn)

        self.b_output = QPlainTextEdit()
        self.b_output.setReadOnly(True)
        layout.addWidget(self.b_output)
        return w

    def _on_benchmark(self) -> None:
        try:
            self.b_output.setPlainText("Запуск...")
            self.b_output.repaint()
            stats = compare(
                total=self.b_total.value(),
                n=self.b_n.value(),
                a=-5,
                b=5,
                workers=self.b_workers.value(),
            )
            lines = [
                f"Всего кортежей: {stats['total']}",
                f"Длина кортежа: {stats['n']}",
                f"Диапазон: {stats['range']}",
                f"Процессов: {stats['workers']}",
                "",
                f"Последовательно: {stats['sequential_time']:.3f} с",
                f"Параллельно:     {stats['parallel_time']:.3f} с",
                f"Ускорение:       {stats['speedup']:.2f}x",
                "",
                f"Результаты совпадают по размеру: {stats['same_result']}",
            ]
            self.b_output.setPlainText("\n".join(lines))
        except Lab4Error as exc:
            QMessageBox.warning(self, "Ошибка", str(exc))
        except Exception as exc:  # noqa: BLE001
            QMessageBox.critical(self, "Ошибка", str(exc))