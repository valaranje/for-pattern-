"""Домашнее задание. Тема 3: фабрики."""


class SQLiteConnection:
    def connect(self):
        return "sqlite: подключено"


class PostgresConnection:
    def connect(self):
        return "postgres: подключено"


def hw_08(kind):
    if kind == "sqlite":
        return SQLiteConnection()
    if kind == "postgres":
        return PostgresConnection()
    raise ValueError("неизвестная база")


class Dog2:
    def __init__(self, name):
        self.name = name

    def sound(self):
        return f"{self.name}: гав"


class Cat2:
    def __init__(self, name):
        self.name = name

    def sound(self):
        return f"{self.name}: мяу"


class AnimalFactory:
    @classmethod
    def create(cls, kind, name):
        if kind == "dog":
            return Dog2(name)
        if kind == "cat":
            return Cat2(name)
        raise ValueError("неизвестное животное")


class CsvReport:
    def render(self, rows):
        return ";".join(str(r) for r in rows)


class JsonReport:
    def render(self, rows):
        return "{" + ", ".join(f'"{i}": {v}' for i, v in enumerate(rows)) + "}"


def hw_10(fmt):
    if fmt == "csv":
        return CsvReport()
    if fmt == "json":
        return JsonReport()
    raise ValueError("неизвестный формат")