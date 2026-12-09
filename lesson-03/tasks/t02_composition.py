"""Тема 2. Композиция: «has-a», делегирование, внедрение зависимостей."""


class Engine:
    def __init__(self, power):
        self.power = power

    def start(self):
        return "двигатель запущен"


class Car:
    def __init__(self, model, engine):
        self.model = model
        self.engine = engine

    @property
    def horsepower(self):
        return self.engine.power

    def start(self):
        return self.engine.start()


class Address:
    def __init__(self, city, street, house):
        self.city = city
        self.street = street
        self.house = house


class Person:
    def __init__(self, name, address):
        self.name = name
        self.address = address

    def full_address(self):
        a = self.address
        return f"{a.city}, {a.street}, {a.house}"


class Chapter:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages


class Manual:
    def __init__(self, title):
        self.title = title
        self._chapters = []

    def add(self, chapter):
        self._chapters.append(chapter)

    def total_pages(self):
        return sum(chapter.pages for chapter in self._chapters)

    def longest_chapter(self):
        best = None
        for chapter in self._chapters:
            if best is None or chapter.pages > best.pages:
                best = chapter
        return best.title if best else None


class Service:
    def __init__(self, name, logger):
        self.name = name
        self.logger = logger

    def run(self, x):
        self.logger.log(f"старт: {x}")
        result = f"готово: {x}"
        self.logger.log(f"финиш: {x}")
        return result


class Track:
    def __init__(self, title, duration):
        self.title = title
        self.duration = duration


class Playlist:
    def __init__(self, name):
        self.name = name
        self._tracks = []

    def add(self, track):
        self._tracks.append(track)

    def total_duration(self):
        return sum(track.duration for track in self._tracks)

    def find(self, title):
        for track in self._tracks:
            if track.title == title:
                return track
        return None


class Item:
    def __init__(self, name, price, quantity=1):
        self.name = name
        self.price = price
        self.quantity = quantity


class Cart:
    def __init__(self):
        self._items = []

    def add(self, item):
        self._items.append(item)

    def total(self):
        return sum(item.price * item.quantity for item in self._items)

    def most_expensive(self):
        if not self._items:
            return None
        return max(self._items, key=lambda item: item.price)