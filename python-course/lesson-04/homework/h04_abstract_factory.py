"""Домашнее задание. Тема 4: Abstract Factory."""


class Header:
    def __init__(self, theme):
        self.theme = theme

    def render(self):
        return f"[{self.theme}] шапка"


class Footer:
    def __init__(self, theme):
        self.theme = theme

    def render(self):
        return f"[{self.theme}] подвал"


class LightPageFactory:
    def create_header(self):
        return Header("light")

    def create_footer(self):
        return Footer("light")


class DarkPageFactory:
    def create_header(self):
        return Header("dark")

    def create_footer(self):
        return Footer("dark")


def hw_12(factory):
    return f"{factory.create_header().render()}\n{factory.create_footer().render()}"


class MobileMenu:
    def __init__(self):
        self.platform = "mobile"

    def show(self):
        return "меню: гамбургер"


class DesktopMenu:
    def __init__(self):
        self.platform = "desktop"

    def show(self):
        return "меню: панель сверху"


class MobileUIFactory:
    def create_menu(self):
        return MobileMenu()


class DesktopUIFactory:
    def create_menu(self):
        return DesktopMenu()


def hw_14(first, second):
    return first.create_menu().platform == second.create_menu().platform