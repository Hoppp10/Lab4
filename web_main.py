# -*- coding: utf-8 -*-
"""
Веб-версия Lab4 на FastAPI.
Использует ту же логику из tasks.py и benchmark.py, что и GUI.
"""
import os
from fastapi import FastAPI, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from tasks import (
    cities_cycle_generator,
    take_first,
    build_matrix,
    words_to_table,
    format_table,
)
from benchmark import compare
from exceptions import Lab4Error

app = FastAPI(title="Lab4 Web API", description="Веб-версия для ЛР4 (Вариант 5)")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(BASE_DIR, "web")

# Монтируем статику (CSS)
if os.path.exists(WEB_DIR):
    app.mount("/web", StaticFiles(directory=WEB_DIR), name="web")

# --- HTML маршруты ---
@app.get("/", response_class=HTMLResponse)
def index():
    """Главная страница с интерфейсом."""
    index_path = os.path.join(WEB_DIR, "index.html")
    if not os.path.exists(index_path):
        return HTMLResponse("<h1>Ошибка: web/index.html не найден</h1>", status_code=500)
    with open(index_path, "r", encoding="utf-8") as f:
        html = f.read()
    return HTMLResponse(html)

# --- API маршруты ---
@app.get("/api/task1")
def api_task1(n: int = 20):
    """Генератор городов по циклу."""
    try:
        gen = cities_cycle_generator()
        items = take_first(gen, n)
        return {"items": items}
    except Lab4Error as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/api/task2")
def api_task2(rows: int = 20, cols: int = 20, a: int = -5, b: int = 5):
    """Генератор кортежей и матрица."""
    try:
        matrix = build_matrix(rows=rows, cols=cols, a=a, b=b)
        return {"matrix": matrix}
    except Lab4Error as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/task3")
def api_task3(text: str = Form(...)):
    """Таблица из 3 столбцов через zip."""
    try:
        table = words_to_table(text)
        return {"table": table}
    except Lab4Error as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/api/benchmark")
def api_benchmark(total: int = 200_000, n: int = 20, workers: int = 4):
    """Запуск бенчмарка (ProcessPoolExecutor)."""
    try:
        stats = compare(total=total, n=n, a=-5, b=5, workers=workers)
        return {
            "total": stats["total"],
            "n": stats["n"],
            "workers": stats["workers"],
            "sequential_time": round(stats["sequential_time"], 3),
            "parallel_time": round(stats["parallel_time"], 3),
            "speedup": round(stats["speedup"], 2),
            "same_result": stats["same_result"],
        }
    except Lab4Error as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))