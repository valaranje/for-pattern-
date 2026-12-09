"""Тема 5. Абстрактные классы и интерфейсы (модуль abc)."""

import math
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        raise NotImplementedError("Реализуйте Shape.area")


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Animal(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def speak(self):
        raise NotImplementedError("Реализуйте Animal.speak")

    def introduce(self):
        return f"Я говорю: {self.speak()}"


class Cat(Animal):
    def speak(self):
        return "мяу"


class Vehicle(ABC):
    @property
    @abstractmethod
    def max_speed(self):
        raise NotImplementedError("Реализуйте Vehicle.max_speed")


class Car(Vehicle):
    def __init__(self, model):
        self.model = model

    @property
    def max_speed(self):
        return 220


class Plugin(ABC):
    @abstractmethod
    def run(self):
        raise NotImplementedError("Реализуйте Plugin.run")

    @classmethod
    def subclasses(cls):
        return sorted(sub.__name__ for sub in cls.__subclasses__())


class Serializable(ABC):
    @abstractmethod
    def to_dict(self):
        raise NotImplementedError("Реализуйте Serializable.to_dict")


def task_35(items):
    return [item.to_dict() for item in items]


class Item:
    def __init__(self, name, value):
        self.name = name
        self.value = value


class Box(ABC):
    @abstractmethod
    def add(self, item):
        raise NotImplementedError("Реализуйте Box.add")

    @abstractmethod
    def empty(self):
        raise NotImplementedError("Реализуйте Box.empty")

    @abstractmethod
    def count(self):
        raise NotImplementedError("Реализуйте Box.count")


class ListBox(Box):
    def __init__(self):
        self._items = []

    def add(self, item):
        self._items.append(item)

    def empty(self):
        items, self._items = self._items, []
        return items

    def count(self):
        return len(self._items)


class DictBox(Box):
    def __init__(self):
        self._items = {}
        self._next_key = 0

    def add(self, item):
        self._items[self._next_key] = item
        self._next_key += 1

    def empty(self):
        items = list(self._items.values())
        self._items = {}
        self._next_key = 0
        return items

    def count(self):
        return len(self._items)


def task_36(*boxes):
    items = []
    for box in boxes:
        items.extend(box.empty())

    if not boxes:
        return

    base, extra = divmod(len(items), len(boxes))
    index = 0
    for i, box in enumerate(boxes):
        take = base + (1 if i < extra else 0)
        for item in items[index:index + take]:
            box.add(item)
        index += take