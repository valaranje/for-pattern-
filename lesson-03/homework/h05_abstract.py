"""Домашнее задание. Тема 5: абстрактные классы."""

from abc import ABC, abstractmethod


class SoundSource(ABC):
    @abstractmethod
    def make_sound(self):
        raise NotImplementedError("Реализуйте SoundSource.make_sound")

    def speak(self, times=1):
        return " ".join(self.make_sound() for _ in range(times))


class DogSound(SoundSource):
    def make_sound(self):
        return "гав"


class Storage(ABC):
    @abstractmethod
    def save(self, key, value):
        raise NotImplementedError("Реализуйте Storage.save")

    @abstractmethod
    def load(self, key):
        raise NotImplementedError("Реализуйте Storage.load")


class MemoryStorage(Storage):
    def __init__(self):
        self._data = {}

    def save(self, key, value):
        self._data[key] = value

    def load(self, key):
        return self._data.get(key)


class Sealed:
    def __init_subclass__(cls, **kwargs):
        raise TypeError("от класса Sealed нельзя наследоваться")