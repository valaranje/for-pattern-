"""Домашнее задание. Тема 4: миксины и MRO."""


class DescribeMixin:
    def describe(self):
        attrs = ", ".join(f"{k}={v}" for k, v in self.__dict__.items())
        return f"{type(self).__name__}: {attrs}"


class EqMixin:
    def fields(self):
        raise NotImplementedError("Носитель миксина должен реализовать fields()")

    def __eq__(self, other):
        if type(self) is not type(other):
            return False
        return all(
            getattr(self, name) == getattr(other, name)
            for name in self.fields()
        )


class Book(EqMixin):
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def fields(self):
        return ("title", "author")


class P:
    def who(self):
        return "P"


class Q(P):
    def who(self):
        return "Q->" + super().who()


class R(P):
    def who(self):
        return "R->" + super().who()


class S(Q, R):
    def who(self):
        return "S->" + super().who()


class StatsMixin:
    def remember(self, value):
        if not hasattr(self, "_log"):
            self._log = []
        self._log.append(value)

    def average(self):
        log = getattr(self, "_log", [])
        if not log:
            return 0
        return sum(log) / len(log)