"""Тема 6. Наследование vs композиция: стратегии, делегирование, правила."""


class Formatter:
    def __init__(self, strategy=None):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def render(self, text):
        if self.strategy is None:
            return text
        return self.strategy(text)


class SortAscending:
    def sort(self, data):
        return sorted(data)


class SortDescending:
    def sort(self, data):
        return sorted(data, reverse=True)


class Sorter:
    def __init__(self, strategy):
        self.strategy = strategy

    def sort(self, data):
        return self.strategy.sort(data)


class WalkMode:
    def move(self):
        return "иду"


class FlyMode:
    def move(self):
        return "лечу"


class Robot:
    def __init__(self, name, mode):
        self.name = name
        self.mode = mode

    def set_mode(self, mode):
        self.mode = mode

    def move(self):
        return self.mode.move()


class ConsoleChannel:
    def send(self, message):
        return f"[консоль] {message}"


class EmailChannel:
    def send(self, message):
        return f"[почта] {message}"


class NotificationSender:
    def __init__(self, channel):
        self.channel = channel

    def send(self, message):
        return self.channel.send(message)


class Validator:
    def __init__(self, rules):
        self.rules = rules

    def validate(self, value):
        return [name for name, predicate in self.rules if not predicate(value)]


class Learner:
    def __init__(self):
        self.courses = []

    def enrol(self, course):
        self.courses.append(course)


class Teacher:
    def __init__(self):
        self.courses_taught = []

    def assign_teaching(self, course):
        self.courses_taught.append(course)


class Person:
    def __init__(self, name, learner=None, teacher=None):
        self.name = name
        self.learner = learner
        self.teacher = teacher

    def enrol(self, course):
        if self.learner is None:
            raise RuntimeError("нет компонента learner")
        self.learner.enrol(course)

    def assign_teaching(self, course):
        if self.teacher is None:
            raise RuntimeError("нет компонента teacher")
        self.teacher.assign_teaching(course)