"""Домашнее задание. Тема 2: Singleton."""


class Capital:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.name = "не установлен"
        return cls._instance

    def rename(self, new_name):
        self.name = new_name


class Fibonacci:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._reset()
        return cls._instance

    def _reset(self):
        self._a = 0
        self._b = 1

    def next(self):
        value = self._a
        self._a, self._b = self._b, self._a + self._b
        return value


class God:
    _instance = None
    _prayers = 0

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def pray(self):
        type(self)._prayers += 1

    @classmethod
    def prayers(cls):
        return cls._prayers