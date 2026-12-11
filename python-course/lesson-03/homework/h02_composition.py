"""Домашнее задание. Тема 2: композиция и делегирование."""


class BoatEngine:
    def __init__(self, hp):
        self.hp = hp

    def start(self):
        return "двигатель заведён"


class Boat:
    def __init__(self, name, engine):
        self.name = name
        self.engine = engine

    def sail(self):
        return f"{self.name}: {self.engine.start()}"


class Page:
    def __init__(self, title, words):
        self.title = title
        self.words = words


class Notebook:
    def __init__(self):
        self._pages = []

    def add_page(self, page):
        self._pages.append(page)

    def total_words(self):
        return sum(page.words for page in self._pages)

    def longest_page(self):
        best = None
        for page in self._pages:
            if best is None or page.words > best.words:
                best = page
        return best.title if best else None


class Greeter:
    def __init__(self, logger):
        self.logger = logger

    def greet(self, name):
        self.logger.log(f"приветствие: {name}")
        return f"Привет, {name}!"