# -*- coding: utf-8 -*-
import os
import sys
import traceback
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUTPUT_FILENAME = "Lab4_Report.docx"
FONT_MAIN = "Times New Roman"
FONT_CODE = "Courier New"
SIZE_MAIN = 14
SIZE_CODE = 11

def set_paragraph_format(paragraph, first_line_indent=True, alignment=WD_ALIGN_PARAGRAPH.JUSTIFY):
    pf = paragraph.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(0)
    pf.space_before = Pt(0)
    if first_line_indent:
        pf.first_line_indent = Cm(1.25)
    paragraph.alignment = alignment

def add_run(paragraph, text, font_name=FONT_MAIN, size=SIZE_MAIN, bold=False, italic=False):
    run = paragraph.add_run(text)
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font_name)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    return run

def add_body_paragraph(doc, text):
    p = doc.add_paragraph()
    set_paragraph_format(p)
    add_run(p, text)
    return p

def add_heading_1(doc, text):
    p = doc.add_paragraph()
    set_paragraph_format(p, first_line_indent=False, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    add_run(p, text, bold=True)
    return p

def add_heading_2(doc, text):
    p = doc.add_paragraph()
    set_paragraph_format(p, first_line_indent=True, alignment=WD_ALIGN_PARAGRAPH.LEFT)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    add_run(p, text, bold=True)
    return p

def add_caption(doc, text):
    p = doc.add_paragraph()
    set_paragraph_format(p, first_line_indent=False, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    p.paragraph_format.space_after = Pt(8)
    add_run(p, text, size=12, italic=True)
    return p

def add_placeholder(doc, caption):
    p = doc.add_paragraph()
    set_paragraph_format(p, first_line_indent=False, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_run(p, "[МЕСТО ДЛЯ СКРИНШОТА]", size=12, italic=True)
    add_caption(doc, caption)

def add_code_block(doc, code):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_after = Pt(0)
    pf.space_before = Pt(0)
    pf.first_line_indent = Cm(0)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "F2F2F2")
    pPr.append(shd)
    run = p.add_run(code)
    run.font.name = FONT_CODE
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CODE)
    run.font.size = Pt(SIZE_CODE)

def add_table(doc, headers, rows, col_widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]
        set_paragraph_format(p, first_line_indent=False, alignment=WD_ALIGN_PARAGRAPH.CENTER)
        add_run(p, h, bold=True, size=12)
    for row_data in rows:
        cells = table.add_row().cells
        for i, val in enumerate(row_data):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            set_paragraph_format(p, first_line_indent=False, alignment=WD_ALIGN_PARAGRAPH.LEFT)
            add_run(p, str(val), size=12)
    if col_widths:
        for i, w in enumerate(col_widths):
            for row in table.rows:
                row.cells[i].width = Cm(w)
    return table

def add_page_break(doc):
    p = doc.add_paragraph()
    p.add_run().add_break(WD_BREAK.PAGE)

def setup_styles(doc):
    style = doc.styles["Normal"]
    style.font.name = FONT_MAIN
    style.font.size = Pt(SIZE_MAIN)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), FONT_MAIN)
    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2)
        section.right_margin = Cm(1)

def build_title_page(doc):
    lines = [
        "Министерство образования и науки РФ",
        "Федеральное государственное бюджетное образовательное учреждение",
        "высшего образования",
        "«Тверской государственный технический университет»",
        "(ФГБОУ ВО «ТвГТУ»)",
        "Кафедра программного обеспечения",
    ]
    for line in lines:
        p = doc.add_paragraph()
        set_paragraph_format(p, first_line_indent=False, alignment=WD_ALIGN_PARAGRAPH.CENTER)
        add_run(p, line, size=12)
    for _ in range(6):
        doc.add_paragraph()
    p = doc.add_paragraph()
    set_paragraph_format(p, first_line_indent=False, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_run(p, "Отчёт по лабораторной работе № 4", size=16, bold=True)
    p = doc.add_paragraph()
    set_paragraph_format(p, first_line_indent=False, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_run(p, "по дисциплине «Теория алгоритмов»", size=14)
    p = doc.add_paragraph()
    set_paragraph_format(p, first_line_indent=False, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_run(p, "«Функции-генераторы и работа со встроенными функциями Python»", size=14, bold=True)
    for _ in range(4):
        doc.add_paragraph()
    right_lines = [
        "Выполнил: студент 3-го курса",
        "группы Б.ПИН.РИС-24.06",
        "Грязев Дмитрий Александрович",
        "",
        "Проверила:",
        "Лисничук Арина Бахытжановна",
    ]
    for line in right_lines:
        p = doc.add_paragraph()
        set_paragraph_format(p, first_line_indent=False, alignment=WD_ALIGN_PARAGRAPH.RIGHT)
        add_run(p, line, size=13)
    for _ in range(4):
        doc.add_paragraph()
    p = doc.add_paragraph()
    set_paragraph_format(p, first_line_indent=False, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_run(p, "Тверь 2026", size=13)
    add_page_break(doc)

def build_toc(doc):
    add_heading_1(doc, "Оглавление")
    items = [
        "1. Задание",
        "   1.1. Постановка задачи",
        "   1.2. Условия и уровень сложности",
        "   1.3. Репозиторий и состав работы",
        "2. Описание проделанной работы",
        "   2.1. Архитектура приложения",
        "   2.2. Задача 1 — генератор городов по циклу",
        "   2.3. Задача 2 — генератор кортежей и матрица 20×20",
        "   2.4. Задача 3 — таблица из трёх столбцов через zip",
        "   2.5. Собственные исключения",
        "   2.6. Настольная версия PySide6 (QTabWidget)",
        "   2.7. Параллельная версия генератора (Well-done)",
        "3. Тестирование программы",
        "   3.1. Автоматические тесты pytest",
        "   3.2. Проверка GUI",
        "   3.3. Проверка бенчмарка",
        "4. Заключение",
        "5. Список использованных источников",
        "6. Листинг кода",
    ]
    for item in items:
        p = doc.add_paragraph()
        set_paragraph_format(p, first_line_indent=False, alignment=WD_ALIGN_PARAGRAPH.LEFT)
        add_run(p, item, size=13)
    add_page_break(doc)

def build_section_1(doc):
    add_heading_1(doc, "1. Задание")
    add_heading_2(doc, "1.1. Постановка задачи")
    add_body_paragraph(doc, "Цель лабораторной работы № 4 — научиться использовать функции-генераторы и встроенные функции Python. По варианту 5 реализовано учебное приложение Lab4, решающее три задачи варианта и демонстрирующее параллельную версию генератора на уровне Well-done.")
    add_body_paragraph(doc, "Приложение имеет настольную версию на PySide6 с четырьмя вкладками (QTabWidget): три задачи варианта и бенчмарк. Дополнительно реализован консольный демо-режим для быстрой проверки без GUI. Все входные данные проходят валидацию, исключительные ситуации обрабатываются собственными исключениями.")
    add_heading_2(doc, "1.2. Условия и уровень сложности")
    add_body_paragraph(doc, "Работа выполнена на уровне Well-done. Требования уровня Rare включают решение трёх задач варианта, обработку исключительных ситуаций и README.md. Уровень Medium добавляет UI на PySide6/Qt6 (рекомендуется QTabWidget) и тесты pytest. Уровень Well-done требует многопоточную или параллельную версию генератора с демонстрацией повышения производительности.")
    add_table(doc, ["Уровень", "Реализация Lab4"], [
        ["Rare", "Три задачи варианта 5: генератор городов по циклу (1 000 000 наименований), генератор кортежей + матрица 20×20, таблица из трёх столбцов через zip. Собственные исключения Lab4Error, InvalidInputError, EmptyInputError. README.md на русском."],
        ["Medium", "Окно PySide6 с QTabWidget на четыре вкладки (Задача 1, Задача 2, Задача 3, Бенчмарк), меню «Файл → Выход» и «Справка → О программе». Тесты pytest для задач и бенчмарка."],
        ["Well-done", "Параллельная генерация через concurrent.futures.ProcessPoolExecutor. Бенчмарк сравнивает однопоточную и параллельную версии по времени и выводит ускорение."],
    ], col_widths=[3.0, 13.0])
    add_heading_2(doc, "1.3. Репозиторий и состав работы")
    add_body_paragraph(doc, "Исходный код, тесты и инструкция запуска находятся в репозитории:")
    p = doc.add_paragraph()
    set_paragraph_format(p, first_line_indent=True, alignment=WD_ALIGN_PARAGRAPH.LEFT)
    add_run(p, "[ВСТАВЬТЕ ССЫЛКУ НА РЕПОЗИТОРИЙ]", bold=True)
    add_body_paragraph(doc, "Версия, описанная в отчёте, соответствует состоянию репозитория на момент сдачи.")
    add_page_break(doc)

def build_section_2(doc):
    add_heading_1(doc, "2. Описание проделанной работы")
    add_heading_2(doc, "2.1. Архитектура приложения")
    add_body_paragraph(doc, "Проект разделён на модули: tasks.py содержит три задачи варианта, benchmark.py — параллельную версию генератора и бенчмарк, exceptions.py — иерархию собственных исключений. GUI-слой вынесен в пакет ui (main_window.py), точка входа — main.py. Консольный демо-режим — cli.py. Тесты pytest лежат в пакете tests.")
    add_body_paragraph(doc, "Такое разделение позволяет запускать задачи как из GUI, так и из консоли, не дублируя логику. GUI вызывает те же функции, что и cli.py, и обрабатывает исключения Lab4Error, показывая пользователю понятное сообщение.")
    add_placeholder(doc, "Рисунок 1 — Архитектура приложения Lab4")

    add_heading_2(doc, "2.2. Задача 1 — генератор городов по циклу")
    add_body_paragraph(doc, "Дан список городов cities. Требуется генератор, который бесконечно выдаёт названия по циклу — дойдя до конца списка, возвращается в начало. Выводятся первые 20 наименований.")
    add_body_paragraph(doc, "Реализация использует itertools.cycle, который хранит только исходный список и текущую позицию. Память остаётся O(len(cities)), а не O(N) для миллиона элементов, что и составляет смысл генератора. Для извлечения первых N элементов используется itertools.islice. Дополнительно предусмотрена функция take_first, которая проверяет, что N не отрицательное, и при нарушении бросает InvalidInputError.")
    add_code_block(doc, "def cities_cycle_generator(cities=None):\n    if cities is None:\n        cities = CITIES\n    if not cities:\n        raise EmptyInputError(\"Список городов пуст\")\n    yield from itertools.cycle(cities)\n")

    add_heading_2(doc, "2.3. Задача 2 — генератор кортежей и матрица 20×20")
    add_body_paragraph(doc, "Функция-генератор random_tuples_generator(n, a, b) бесконечно выдаёт кортежи длины n из случайных целых чисел в диапазоне [a; b]. Параметры n, a, b — аргументы генератора. Случайное число выбирается функцией random.randint(a, b).")
    add_body_paragraph(doc, "На основе генератора строится двумерная коллекция размером 20×20 из случайных чисел в диапазоне [-5; 5]. Трактовка: матрица 20 строк по 20 столбцов, где каждая строка — кортеж из 20 чисел. Генератор выдаёт кортежи длины 20, и с помощью генератора списков берётся ровно 20 таких кортежей. Параметры rows, cols, a, b проверяются: rows > 0, cols > 0, a ≤ b, иначе бросается InvalidInputError.")
    add_code_block(doc, "def build_matrix(rows, cols, a, b):\n    if rows <= 0 or cols <= 0:\n        raise InvalidInputError(\"size\", \"Размеры должны быть > 0\")\n    if a > b:\n        raise InvalidInputError(\"range\", \"a не может быть больше b\")\n    gen = random_tuples_generator(cols, a, b)\n    return [next(gen) for _ in range(rows)]\n")

    add_heading_2(doc, "2.4. Задача 3 — таблица из трёх столбцов через zip")
    add_body_paragraph(doc, "На вход поступает строка слов через пробел. Нужно построить таблицу из трёх столбцов и N строк; лишнее слово, не влезающее в полную строку, отбрасывается. Реализация через zip: слова разбиваются на три последовательности words[0::3], words[1::3], words[2::3], и zip останавливается на самой короткой — лишние элементы автоматически отбрасываются.")
    add_body_paragraph(doc, "Альтернативный вариант zip(*[iter(words)] * 3) работает так же, но менее читаем. Выбран явный вариант с тремя срезами как более понятный. При пустой строке или строке из одних пробелов бросается EmptyInputError.")
    add_code_block(doc, "def words_to_table(text):\n    words = text.split()\n    if not words:\n        raise EmptyInputError(\"Строка не содержит слов\")\n    return list(zip(words[0::3], words[1::3], words[2::3]))\n")

    add_heading_2(doc, "2.5. Собственные исключения")
    add_body_paragraph(doc, "Иерархия исключений построена от базового Lab4Error. Наследники: InvalidInputError (некорректные входные данные, хранит поле и сообщение), EmptyInputError (пустой ввод), GeneratorError (ошибка при работе генератора). Разделение позволяет GUI и консоли ловить только свои ошибки и отличать их от системных.")
    add_code_block(doc, "class Lab4Error(Exception): ...\nclass InvalidInputError(Lab4Error):\n    def __init__(self, field, message):\n        self.field = field\n        self.message = message\n        super().__init__(f\"{field}: {message}\")\nclass EmptyInputError(Lab4Error): ...\nclass GeneratorError(Lab4Error): ...\n")

    add_heading_2(doc, "2.6. Настольная версия PySide6 (QTabWidget)")
    add_body_paragraph(doc, "Главное окно MainWindow создаёт QTabWidget с четырьмя вкладками: Задача 1 (генератор городов), Задача 2 (генератор кортежей и матрица), Задача 3 (таблица через zip), Бенчмарк (сравнение однопоточной и параллельной версий). Меню «Файл → Выход» закрывает приложение, «Справка → О программе» показывает информацию о версии.")
    add_body_paragraph(doc, "На каждой вкладке задачи есть поля ввода параметров (QSpinBox/QLineEdit), кнопка запуска и QPlainTextEdit для вывода результата. Все обработчики ловят Lab4Error и показывают QMessageBox.warning, что исключает падение приложения при некорректном вводе.")
    add_placeholder(doc, "Рисунок 2 — Главное окно Lab4, вкладка «Задача 1»")
    add_placeholder(doc, "Рисунок 3 — Вкладка «Задача 2», матрица 20×20")
    add_placeholder(doc, "Рисунок 4 — Вкладка «Задача 3», таблица через zip")

    add_heading_2(doc, "2.7. Параллельная версия генератора (Well-done)")
    add_body_paragraph(doc, "Требование Well-done — многопоточная или параллельная версия генератора с демонстрацией повышения производительности. Важно: в CPython есть GIL (Global Interpreter Lock), поэтому обычные потоки threading не дают ускорения для CPU-bound задач, а генерация случайных чисел — именно CPU-bound. Использование threading привело бы к замедлению из-за накладных расходов на переключение контекста.")
    add_body_paragraph(doc, "Поэтому реализована параллельная версия через concurrent.futures.ProcessPoolExecutor: каждый процесс имеет свой интерпретатор и свой GIL, что даёт реальное ускорение на многоядерных процессорах. Функция run_parallel делит общее количество кортежей на workers примерно равных частей и запускает генерацию каждой части в отдельном процессе. Время замеряется через time.perf_counter(). Бенчмарк сравнивает последовательную и параллельную версии и вычисляет ускорение как seq_time / par_time.")
    add_code_block(doc, "def run_parallel(total, n, a, b, workers=None):\n    if workers is None:\n        workers = os.cpu_count() or 2\n    chunk_sizes = [total // workers] * workers\n    for i in range(total % workers):\n        chunk_sizes[i] += 1\n    tasks = [(size, n, a, b) for size in chunk_sizes if size > 0]\n    start = time.perf_counter()\n    with ProcessPoolExecutor(max_workers=workers) as ex:\n        results = list(ex.map(_generate_chunk, tasks))\n    elapsed = time.perf_counter() - start\n")
    add_placeholder(doc, "Рисунок 5 — Вкладка «Бенчмарк»: время и ускорение")
    add_page_break(doc)

def build_section_3(doc):
    add_heading_1(doc, "3. Тестирование программы")
    add_heading_2(doc, "3.1. Автоматические тесты pytest")
    add_body_paragraph(doc, "Тесты распределены по двум модулям. test_tasks.py проверяет три задачи варианта: порядок и цикличность городов, длину и диапазон кортежей, форму матрицы 20×20, отбрасывание лишнего слова в таблице, а также реакцию на некорректные параметры (n ≤ 0, a > b, пустой список, пустая строка). test_benchmark.py проверяет, что последовательная и параллельная версии дают одинаковый объём результата, и что бенчмарк корректно считает время.")
    add_body_paragraph(doc, "Фикстура в conftest.py фиксирует seed генератора случайных чисел, что делает тесты детерминированными. Параметризация в тестах не используется, но проверки покрывают граничные случаи (0, отрицательные значения, a > b, пустая строка). Запуск: pytest -v.")
    add_placeholder(doc, "Рисунок 6 — Результат выполнения тестов pytest")

    add_heading_2(doc, "3.2. Проверка GUI")
    add_body_paragraph(doc, "В GUI проверяются: работа каждой вкладки, корректность вывода, обработка ошибок ввода (пустой список городов, n ≤ 0, a > b, пустая строка), работа меню «Файл → Выход» и «Справка → О программе». Отдельно проверяется, что после ошибки приложение не падает, а показывает QMessageBox.warning.")
    add_placeholder(doc, "Рисунок 7 — Сообщение об ошибке валидации в GUI")

    add_heading_2(doc, "3.3. Проверка бенчмарка")
    add_body_paragraph(doc, "Бенчмарк запускается на параметрах по умолчанию (200 000 кортежей длины 20, 4 процесса). Проверяется, что время параллельной версии меньше времени последовательной и ускорение > 1 на многоядерной машине. Дополнительно проверяется, что количество кортежей в обеих версиях совпадает с заданным total.")
    add_placeholder(doc, "Рисунок 8 — Результат бенчмарка в консоли (cli.py)")
    add_page_break(doc)

def build_section_4(doc):
    add_heading_1(doc, "4. Заключение")
    add_body_paragraph(doc, "Разработано приложение Lab4, решающее три задачи варианта 5: генератор городов по циклу, генератор кортежей с построением матрицы 20×20, таблица из трёх столбцов через zip. Все задачи оформлены как функции и генераторы и покрыты тестами pytest.")
    add_body_paragraph(doc, "Реализована настольная версия на PySide6 с QTabWidget на четыре вкладки и меню. Добавлены собственные исключения Lab4Error, InvalidInputError, EmptyInputError, что позволяет корректно обрабатывать некорректный ввод и не давать приложению падать.")
    add_body_paragraph(doc, "На уровне Well-done реализована параллельная версия генератора через ProcessPoolExecutor и бенчмарк, сравнивающий её с последовательной версией. Использование процессов вместо потоков обосновано наличием GIL в CPython: для CPU-bound задач потоки не дают ускорения, а процессы масштабируются на многоядерных процессорах.")
    add_page_break(doc)

def build_section_5(doc):
    add_heading_1(doc, "5. Список использованных источников")
    sources = [
        "Выражения-генераторы [Электронный ресурс]. — Режим доступа: https://proproprogs.ru/python_base/python3-vyrazheniya-generatory (дата обращения: 09.12.2026).",
        "Функция-генератор. Оператор yield [Электронный ресурс]. — Режим доступа: https://proproprogs.ru/python_base/python3-funkciya-generator-operator-yield (дата обращения: 09.12.2026).",
        "Функция map. Примеры использования [Электронный ресурс]. — Режим доступа: https://proproprogs.ru/python_base/python3-funkciya-map-primery-ee-ispolzovaniya (дата обращения: 09.12.2026).",
        "Функция filter [Электронный ресурс]. — Режим доступа: https://proproprogs.ru/python_base/python3-funkciya-filter-dlya-otbora-znacheniy-iteriruemyh-obektov (дата обращения: 09.12.2026).",
        "Функция zip. Примеры использования [Электронный ресурс]. — Режим доступа: https://proproprogs.ru/python_base/python3-funkciya-zip-primery-ispolzovaniya (дата обращения: 09.12.2026).",
        "Аргумент key для сортировки коллекций по ключу [Электронный ресурс]. — Режим доступа: https://proproprogs.ru/python_base/python3-argument-key-dlya-sortirovki-kollekciy-po-klyuchu (дата обращения: 09.12.2026).",
        "Функции isinstance и type для проверки типов данных [Электронный ресурс]. — Режим доступа: https://proproprogs.ru/python_base/python3-funkcii-isinstance-i-type-dlya-proverki-tipov-dannyh (дата обращения: 09.12.2026).",
        "Функции all и any [Электронный ресурс]. — Режим доступа: https://proproprogs.ru/python_base/python3-funkcii-all-i-any-primery-ih-ispolzovaniya (дата обращения: 09.12.2026).",
        "Functional Programming HOWTO [Электронный ресурс]. — Режим доступа: https://docs.python.org/3/howto/functional.html (дата обращения: 09.12.2026).",
        "Sorting Techniques [Электронный ресурс]. — Режим доступа: https://docs.python.org/3/howto/sorting.html (дата обращения: 09.12.2026).",
    ]
    for i, s in enumerate(sources, 1):
        p = doc.add_paragraph()
        set_paragraph_format(p, first_line_indent=False, alignment=WD_ALIGN_PARAGRAPH.JUSTIFY)
        add_run(p, f"{i}. {s}")
    add_page_break(doc)

def build_section_6(doc):
    add_heading_1(doc, "6. Листинг кода")
    files = [
        ("exceptions.py", "Иерархия собственных исключений"),
        ("tasks.py", "Три задачи варианта 5"),
        ("benchmark.py", "Параллельная версия генератора и бенчмарк"),
        ("cli.py", "Консольный демо-режим"),
        ("main.py", "Точка входа GUI"),
        ("ui/main_window.py", "Главное окно PySide6 с QTabWidget"),
        ("tests/conftest.py", "Общие фикстуры pytest"),
        ("tests/test_tasks.py", "Тесты трёх задач"),
        ("tests/test_benchmark.py", "Тесты бенчмарка"),
        ("requirements.txt", "Зависимости проекта"),
    ]
    base_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(base_dir)
    for idx, (path, description) in enumerate(files, 1):
        add_heading_2(doc, f"6.{idx}. {path}")
        add_body_paragraph(doc, description + ".")
        full_path = os.path.join(project_root, path)
        if os.path.exists(full_path):
            with open(full_path, "r", encoding="utf-8") as f:
                code = f.read()
            add_code_block(doc, code)
        else:
            add_body_paragraph(doc, f"[Файл {path} не найден по пути {full_path}]")

def main():
    print("[INFO] Building Lab4 report...")
    doc = Document()
    setup_styles(doc)
    build_title_page(doc)
    build_toc(doc)
    build_section_1(doc)
    build_section_2(doc)
    build_section_3(doc)
    build_section_4(doc)
    build_section_5(doc)
    build_section_6(doc)
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), OUTPUT_FILENAME)
    doc.save(output_path)
    print(f"[OK] Saved: {output_path}")

if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("[ERROR] Failed to build document:", file=sys.stderr)
        traceback.print_exc()
        sys.exit(1)
