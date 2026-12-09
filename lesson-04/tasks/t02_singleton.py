"""Тема 2. Singleton: единственный экземпляр через __new__."""


class President:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


class Database:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._data = {"users": 42, "orders": 7}
        return cls._instance

    def query(self, key):
        return self._data.get(key)


class State:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self, "_data"):
            self._data = {}

    def set(self, key, value):
        self._data[key] = value

    def get(self, key, default=None):
        return self._data.get(key, default)


class IdGenerator:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._counter = 0
        return cls._instance

    def next(self):
        self._counter += 1
        return self._counter


class Universe:
    _instance = None
    _creations = 0

    def __new__(cls):
        cls._creations += 1
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    @classmethod
    def creations(cls):
        return cls._creations


class License:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.owner = None
        return cls._instance

    def assign(self, owner):
        if self.owner is not None:
            raise ValueError("лицензия уже выдана")
        self.owner = owner