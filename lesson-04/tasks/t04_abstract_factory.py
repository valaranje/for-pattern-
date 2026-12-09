"""Тема 4. Abstract Factory: семейства продуктов."""


class Button:
    def __init__(self, style):
        self.style = style

    def render(self):
        return f"{self.style} кнопка"


class Checkbox:
    def __init__(self, style):
        self.style = style

    def render(self):
        return f"{self.style} галочка"


class LightFactory:
    def create_button(self):
        return Button("светлая")

    def create_checkbox(self):
        return Checkbox("светлая")


class DarkFactory:
    def create_button(self):
        return Button("тёмная")

    def create_checkbox(self):
        return Checkbox("тёмная")


def task_20(factory):
    return [factory.create_button().render(), factory.create_checkbox().render()]


_FACTORIES = {"light": LightFactory, "dark": DarkFactory}


def task_21(theme):
    cls = _FACTORIES.get(theme)
    if cls is None:
        raise ValueError("неизвестная тема")
    return cls()


class Chair:
    def __init__(self, style):
        self.style = style

    def sit(self):
        return f"{self.style} стул"


class Sofa:
    def __init__(self, style):
        self.style = style

    def lie(self):
        return f"{self.style} диван"


class ModernFactory:
    def create_chair(self):
        return Chair("современный")

    def create_sofa(self):
        return Sofa("современный")


class ClassicFactory:
    def create_chair(self):
        return Chair("классический")

    def create_sofa(self):
        return Sofa("классический")


class TaggedButton:
    def __init__(self, family):
        self.family = family


def task_23(items):
    if not items:
        return True
    first = items[0].family
    return all(item.family == first for item in items)


def task_24(theme):
    return task_20(task_21(theme))