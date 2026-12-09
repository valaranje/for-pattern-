"""Тема 1. Принципы ООП: инкапсуляция, полиморфизм, отношения между объектами."""


class SecretNote:
    def __init__(self, text, pin):
        self.__text = text
        self.__pin = pin
        self._attempts = 0

    def read(self, pin):
        if pin != self.__pin:
            self._attempts += 1
            raise ValueError("неверный пин-код")
        return self.__text

    @property
    def attempts(self):
        return self._attempts


class Product:
    def __init__(self, name, price):
        self.name = name
        self._price = price

    @property
    def price(self):
        return self._price

    def apply_discount(self, percent):
        self._price = round(self._price * (1 - percent / 100), 2)


def task_03(shapes):
    return sum(shape.area() for shape in shapes)


class Driver:
    def __init__(self, name):
        self.name = name


class Car:
    def __init__(self, model):
        self.model = model
        self.driver = None

    def assign_driver(self, driver):
        self.driver = driver

    def drive(self):
        if self.driver is None:
            return "припаркована"
        return f"{self.driver.name} ведёт {self.model}"


class Employee:
    def __init__(self, name):
        self.name = name


class Department:
    def __init__(self, name):
        self.name = name
        self._employees = []

    def add(self, employee):
        self._employees.append(employee)

    def names(self):
        return [employee.name for employee in self._employees]


class Room:
    def __init__(self, title):
        self.title = title


class House:
    def __init__(self, rooms_count):
        self._rooms = [Room(f"комната {i}") for i in range(1, rooms_count + 1)]

    @property
    def rooms(self):
        return self._rooms