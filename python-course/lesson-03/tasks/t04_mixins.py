"""Тема 4. Множественное наследование, миксины и MRO."""

import json


class JSONMixin:
    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False)


class ReprMixin:
    def __repr__(self):
        attrs = ", ".join(f"{k}={v!r}" for k, v in self.__dict__.items())
        return f"{type(self).__name__}({attrs})"


class Point(ReprMixin, JSONMixin):
    def __init__(self, x, y):
        self.x = x
        self.y = y


class A:
    def who(self):
        return "A"


class B(A):
    def who(self):
        return "B->" + super().who()


class C(A):
    def who(self):
        return "C->" + super().who()


class D(B, C):
    def who(self):
        return "D->" + super().who()


class TimestampMixin:
    def stamp(self):
        self._stamps = getattr(self, "_stamps", 0) + 1
        return self._stamps


class ComparableMixin:
    def key(self):
        raise NotImplementedError("Носитель миксина должен реализовать key()")

    def __lt__(self, other):
        return self.key() < other.key()

    def __eq__(self, other):
        return self.key() == other.key()


class Price(ComparableMixin):
    def __init__(self, value):
        self.value = value

    def key(self):
        return self.value