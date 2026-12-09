"""Домашнее задание. Тема 6: когда паттерны не нужны."""


def hw_18(data):
    if not data:
        return {"max": None, "min": None, "len": 0}
    return {"max": max(data), "min": min(data), "len": len(data)}


def hw_19():
    return {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
    }


def hw_20(problem):
    return "несколько реализаций" in problem and "общий интерфейс" in problem