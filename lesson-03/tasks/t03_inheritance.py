"""Тема 3. Наследование: «is-a», переопределение, super(), атрибуты класса."""


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "неизвестный звук"


class Dog(Animal):
    def speak(self):
        return "гав"


class Cat(Animal):
    def speak(self):
        return "мяу"


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def team(self):
        return f"команда из {self.team_size}"


class Vehicle:
    def __init__(self, max_speed):
        self.max_speed = max_speed

    def drive(self):
        return f"еду со скоростью {self.max_speed}"


class ElectricCar(Vehicle):
    def __init__(self, max_speed, battery):
        super().__init__(max_speed)
        self.battery = battery

    def drive(self):
        return f"{super().drive()} (электро, запас {self.battery} кВт·ч)"


class Employee2:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def monthly_pay(self):
        return self.salary


class SalesEmployee(Employee2):
    def __init__(self, name, salary, sales, rate):
        super().__init__(name, salary)
        self.sales = sales
        self.rate = rate

    def monthly_pay(self):
        return super().monthly_pay() + self.sales * self.rate


class SortedList(list):
    def append(self, item):
        super().append(item)
        self.sort()


class Worker:
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"{self.name} работает"


class OfficeWorker(Worker):
    def describe(self):
        return super().describe() + " в офисе"


class Director(OfficeWorker):
    def describe(self):
        return super().describe() + ", руководит"


class Transport:
    wheels = 4

    def info(self):
        return f"колёс: {self.wheels}"


class Bike(Transport):
    wheels = 2


class Wallet:
    def __init__(self):
        self.balance = 0

    def add(self, amount):
        self.balance += amount


class BonusWallet(Wallet):
    def __init__(self):
        super().__init__()
        self.bonus = 0

    def add_bonus(self, points):
        self.bonus += points


class Bird:
    def fly(self):
        return "лечу"


class Penguin(Bird):
    def fly(self):
        return "не умею летать"


def task_21(birds):
    return [bird.fly() for bird in birds]


def task_22(animals):
    return [animal.name for animal in animals if isinstance(animal, Dog)]


class Polygon:
    def __init__(self, sides):
        self.sides = sides

    def perimeter(self):
        return sum(self.sides)

    def name(self):
        raise NotImplementedError("переопределите name")


class Triangle(Polygon):
    def name(self):
        return "треугольник"


def task_24(employees):
    return [(employee.name, employee.monthly_pay()) for employee in employees]