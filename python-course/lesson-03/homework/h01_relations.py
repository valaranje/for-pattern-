"""Домашнее задание. Тема 1: инкапсуляция и отношения."""


class Safe:
    def __init__(self, code):
        self.__code = code
        self._attempts = 0

    def open(self, code):
        if code != self.__code:
            self._attempts += 1
            raise ValueError("неверный код")
        return "открыто"

    @property
    def attempts(self):
        return self._attempts


class Config:
    def __init__(self, **settings):
        self._settings = dict(settings)

    @property
    def settings(self):
        return dict(self._settings)

    def update(self, key, value):
        self._settings[key] = value

    def get(self, key, default=None):
        return self._settings.get(key, default)


class Player:
    def __init__(self, name):
        self.name = name


class Team:
    def __init__(self, name):
        self.name = name
        self._players = []

    def add(self, player):
        self._players.append(player)

    def roster(self):
        return [player.name for player in self._players]


class Course:
    def __init__(self, title):
        self.title = title
        self._students = []

    def enroll(self, student):
        self._students.append(student)

    def students(self):
        return [student.name for student in self._students]


class Student:
    def __init__(self, name):
        self.name = name