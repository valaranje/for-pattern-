"""Тема 5. Порождающие вместе: синглтон + фабрика, ленивые реестры."""


class Logger:
    def __init__(self):
        self.messages = []

    def log(self, message):
        self.messages.append(message)


def task_25():
    if not hasattr(task_25, "_instance"):
        task_25._instance = Logger()
    return task_25._instance


class Pool:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._free = []
            cls._instance._counter = 0
        return cls._instance

    def acquire(self):
        if self._free:
            return self._free.pop()
        self._counter += 1
        return f"conn-{self._counter}"

    def release(self, conn):
        self._free.append(conn)


def task_27(func):
    cache = {}

    def wrapper(*args, **kwargs):
        key = args + tuple(sorted(kwargs.items()))
        if key not in cache:
            cache[key] = func(*args, **kwargs)
        return cache[key]

    wrapper.cache = cache
    return wrapper


class AppConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._data = {}
        return cls._instance

    def set(self, key, value):
        self._data[key] = value

    def get(self, key, default=None):
        return self._data.get(key, default)

    def keys(self):
        return sorted(self._data)


class Registry:
    def __init__(self):
        self._factories = {}
        self._instances = {}

    def register(self, name, factory):
        self._factories[name] = factory

    def get(self, name):
        if name not in self._factories:
            raise KeyError(name)
        if name not in self._instances:
            self._instances[name] = self._factories[name]()
        return self._instances[name]


class SimpleTask:
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"задача {self.name}: простая"


class DelayedTask:
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"задача {self.name}: отложенная"


class TaskFactory:
    @staticmethod
    def create(kind, name):
        if kind == "simple":
            return SimpleTask(name)
        if kind == "delayed":
            return DelayedTask(name)
        raise ValueError("неизвестный тип задачи")


class Scheduler:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._queue = []
        return cls._instance

    def add(self, task):
        self._queue.append(task)

    def run_all(self):
        results = [task.describe() for task in self._queue]
        self._queue = []
        return results