"""Домашнее задание. Тема 1: введение."""

MINI_GROUPS = {
    "порождающие": ["Singleton", "Builder", "Prototype"],
    "поведенческие": ["Observer", "Strategy", "Command"],
}


def hw_01(name):
    for group, names in MINI_GROUPS.items():
        if name in names:
            return group
    return None


def hw_02():
    from tasks import t01_intro
    return sorted(t01_intro.GROUPS["порождающие"])


class Ticker:
    def __init__(self):
        self._current = None
        self._previous = None

    def tick(self, value):
        self._previous = self._current
        self._current = value

    def current(self):
        return self._current

    def previous(self):
        return self._previous


_INTENTS = {
    "Singleton": "единственный экземпляр",
    "Builder": "пошаговая сборка сложного объекта",
    "Observer": "уведомление подписчиков",
}


def hw_04(name):
    return _INTENTS.get(name)