"""Загрузка решений-функций для автопроверки (трек 2).

Используется тестами: файл задачи подгружается как модуль, из него берётся
функция студента. Демонстрационные print() в конце файла задачи на результат
проверки не влияют — вывод во время загрузки подавляется.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import os


def load_module(script_path):
    """Выполнить файл задачи и вернуть его как модуль."""
    script = str(script_path)
    if not os.path.exists(script):
        raise AssertionError(
            f"Не найден файл задачи: {script}.\n"
            "Проверьте, что вы запускаете тест из копии курса с сохранённой структурой папок."
        )
    name = "task_" + os.path.splitext(os.path.basename(script))[0]
    spec = importlib.util.spec_from_file_location(name, script)
    module = importlib.util.module_from_spec(spec)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            spec.loader.exec_module(module)
    except Exception as exc:  # ошибка в коде студента — понятное сообщение
        raise AssertionError(
            f"Файл задачи не удалось выполнить: {type(exc).__name__}: {exc}"
        ) from exc
    return module


def get_function(module, name):
    """Достать из модуля функцию с заданным именем."""
    func = getattr(module, name, None)
    if not callable(func):
        raise AssertionError(
            f"В файле задачи нет функции {name}(...). "
            "Проверьте имя функции — оно должно совпадать с условием."
        )
    return func
