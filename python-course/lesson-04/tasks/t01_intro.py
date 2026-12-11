"""Тема 1. Введение: каталог GoF, мотивация, словарь."""

GROUPS = {
    "порождающие": [
        "Singleton", "Factory Method", "Abstract Factory", "Builder", "Prototype",
    ],
    "структурные": [
        "Adapter", "Bridge", "Composite", "Decorator", "Facade", "Flyweight", "Proxy",
    ],
    "поведенческие": [
        "Chain of Responsibility", "Command", "Interpreter", "Iterator", "Mediator",
        "Memento", "Observer", "State", "Strategy", "Template Method", "Visitor",
    ],
}


def task_01(name):
    for group, patterns in GROUPS.items():
        if name in patterns:
            return group
    return None


def task_02():
    return {group: len(patterns) for group, patterns in GROUPS.items()}


_INTENTS = {
    "единственный экземпляр": "Singleton",
    "семейство связанных объектов": "Abstract Factory",
    "пошаговая сборка сложного объекта": "Builder",
    "копирование готового образца": "Prototype",
    "адаптация чужого интерфейса": "Adapter",
    "уведомление подписчиков": "Observer",
}


def task_03(text):
    for phrase, pattern in _INTENTS.items():
        if phrase in text:
            return pattern
    return None


class Clicker:
    def __init__(self):
        self._count = 0

    def click(self):
        self._count += 1

    def count(self):
        return self._count

    def reset(self):
        self._count = 0


_HTTP_METHODS = {"get", "post", "put", "delete"}


def task_05(method):
    if method in _HTTP_METHODS:
        return f"{method}: обработан"
    return "неизвестный метод"


class AppConfig:
    def __init__(self):
        self._data = {}

    def set(self, key, value):
        self._data[key] = value

    def get(self, key, default=None):
        return self._data.get(key, default)

    def keys(self):
        return sorted(self._data)