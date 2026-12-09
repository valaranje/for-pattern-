"""Тема 6. Когда паттерны не нужны: анти-паттерны и YAGNI."""


def task_31(problem):
    if "единственный" in problem:
        return "singleton"
    if "несколько типов" in problem:
        return "factory"
    return "никакой"


def task_32(value):
    return f"{value:.2f} ₽"


CONFIG = {
    "host": "localhost",
    "port": 5432,
}


def task_33():
    return CONFIG


_SOUNDS = {"кот": "мяу", "собака": "гав", "корова": "му"}


def task_34(animal):
    return _SOUNDS.get(animal, "...")


class ConsoleChannel:
    def send(self, message):
        return f"[консоль] {message}"


class EmailChannel:
    def send(self, message):
        return f"[почта] {message}"


class Notifier:
    def __init__(self, channels):
        self.channels = channels

    def notify(self, message):
        return [channel.send(message) for channel in self.channels]


_SITUATIONS = {
    "один экземпляр и глобальный доступ": "Singleton",
    "семейство продуктов одной темы": "Abstract Factory",
    "подкласс решает, что создавать": "Factory Method",
    "простая функция решает задачу": "никакой",
}


def task_36(situation):
    for phrase, pattern in _SITUATIONS.items():
        if phrase in situation:
            return pattern
    return None