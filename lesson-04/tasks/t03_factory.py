"""Тема 3. Фабричные функции и Factory Method."""

import math


class Car:
    name = "автомобиль"


class Truck:
    name = "грузовик"


class Bike:
    name = "мотоцикл"


class Ship:
    name = "судно"


class Circle:
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2


class Rect:
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h


_TRANSPORTS = {"car": Car, "truck": Truck, "bike": Bike}


def task_13(kind):
    cls = _TRANSPORTS.get(kind)
    if cls is None:
        raise ValueError("неизвестный транспорт")
    return cls()


class TransportFactory:
    @classmethod
    def create(cls, kind):
        return task_13(kind)


class Logistics:
    def create_transport(self):
        raise NotImplementedError("выберите тип логистики")

    def deliver(self):
        transport = self.create_transport()
        return f"{transport.name} доставляет груз"


class RoadLogistics(Logistics):
    def create_transport(self):
        return Car()


class SeaLogistics(Logistics):
    def create_transport(self):
        return Ship()


class ShapeFactory:
    def __init__(self):
        self._registry = {}

    def register(self, name, cls):
        self._registry[name] = cls

    def create(self, name, **kwargs):
        cls = self._registry.get(name)
        if cls is None:
            raise ValueError("неизвестный продукт")
        return cls(**kwargs)


_RULES = {
    "positive": lambda value: value > 0,
    "even": lambda value: value % 2 == 0,
    "nonempty": lambda value: bool(value),
}


def task_17(rule):
    func = _RULES.get(rule)
    if func is None:
        raise ValueError("неизвестное правило")
    return func


def task_18(shape, **params):
    if shape == "circle":
        return Circle(r=params["r"])
    if shape == "rect":
        return Rect(w=params["w"], h=params["h"])
    if shape == "square":
        side = params["side"]
        return Rect(w=side, h=side)
    raise ValueError("неизвестная фигура")