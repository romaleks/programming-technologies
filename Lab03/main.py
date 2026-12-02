
from abc import ABC, abstractmethod
from dataclasses import dataclass
from threading import Lock


# ============================================================
# 1. SINGLETON (ОДИНОЧКА)
# ============================================================

class Settings:
    _instance = None
    _lock = Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._initialized = False

        return cls._instance

    def __init__(self):
        if self._initialized:
            return

        self.theme = "light"
        self.language = "ru"
        self._initialized = True

    def show_settings(self):
        print(f"Theme: {self.theme}")
        print(f"Language: {self.language}")


def singleton_example():
    print("\n========== SINGLETON ==========")

    settings1 = Settings()
    settings2 = Settings()

    settings1.theme = "dark"

    print("Are objects identical:", settings1 is settings2)
    settings2.show_settings()


# ============================================================
# 2. FACTORY METHOD (ФАБРИЧНЫЙ МЕТОД)
# ============================================================

# Abstract Product
class Logger(ABC):

    @abstractmethod
    def log(self, message: str) -> None:
        pass


# Concrete Product 1
class ConsoleLogger(Logger):

    def log(self, message: str) -> None:
        print(f"[CONSOLE] {message}")


# Concrete Product 2
class FileLogger(Logger):

    def __init__(self, filename: str):
        self.filename = filename

    def log(self, message: str) -> None:
        with open(self.filename, "a", encoding="utf-8") as file:
            file.write(message + "\n")


# Abstract Creator
class LoggerCreator(ABC):

    @abstractmethod
    def create_logger(self) -> Logger:
        pass

    def log_message(self, message: str) -> None:
        logger = self.create_logger()
        logger.log(message)


# Concrete Creator 1
class ConsoleCreator(LoggerCreator):

    def create_logger(self) -> Logger:
        return ConsoleLogger()


# Concrete Creator 2
class FileCreator(LoggerCreator):

    def create_logger(self) -> Logger:
        return FileLogger("app.log")


def factory_method_example():
    print("\n========== FACTORY METHOD ==========")

    console_creator = ConsoleCreator()
    console_creator.log_message("Application started")

    file_creator = FileCreator()
    file_creator.log_message("Application saved to file")


# ============================================================
# 3. ABSTRACT FACTORY (АБСТРАКТНАЯ ФАБРИКА)
# ============================================================

# Abstract Products
class Button(ABC):

    @abstractmethod
    def paint(self) -> str:
        pass


class Checkbox(ABC):

    @abstractmethod
    def paint(self) -> str:
        pass


# Concrete Products: Windows
class WindowsButton(Button):

    def paint(self) -> str:
        return "Windows Button"


class WindowsCheckbox(Checkbox):

    def paint(self) -> str:
        return "Windows Checkbox"


# Concrete Products: macOS
class MacButton(Button):

    def paint(self) -> str:
        return "macOS Button"


class MacCheckbox(Checkbox):

    def paint(self) -> str:
        return "macOS Checkbox"


# Abstract Factory
class GUIFactory(ABC):

    @abstractmethod
    def create_button(self) -> Button:
        pass

    @abstractmethod
    def create_checkbox(self) -> Checkbox:
        pass


# Concrete Factory: Windows
class WindowsFactory(GUIFactory):

    def create_button(self) -> Button:
        return WindowsButton()

    def create_checkbox(self) -> Checkbox:
        return WindowsCheckbox()


# Concrete Factory: macOS
class MacFactory(GUIFactory):

    def create_button(self) -> Button:
        return MacButton()

    def create_checkbox(self) -> Checkbox:
        return MacCheckbox()


# Client
class Application:

    def __init__(self, factory: GUIFactory):
        self.button = factory.create_button()
        self.checkbox = factory.create_checkbox()

    def paint(self) -> None:
        print(self.button.paint())
        print(self.checkbox.paint())


def abstract_factory_example():
    print("\n========== ABSTRACT FACTORY ==========")

    print("\nWindows application:")
    windows_app = Application(WindowsFactory())
    windows_app.paint()

    print("\nmacOS application:")
    mac_app = Application(MacFactory())
    mac_app.paint()


# ============================================================
# 4. BUILDER (СТРОИТЕЛЬ)
# ============================================================

# Product
@dataclass(frozen=True)
class Pizza:
    dough: str
    sauce: str
    toppings: tuple[str, ...]

    def describe(self) -> None:
        print(f"Dough: {self.dough}")
        print(f"Sauce: {self.sauce}")
        print(f"Toppings: {', '.join(self.toppings)}")


# Concrete Builder
class PizzaBuilder:

    def __init__(self, dough: str, sauce: str):
        self.dough = dough
        self.sauce = sauce
        self.toppings = []

    def add(self, topping: str):
        self.toppings.append(topping)
        return self

    def build(self) -> Pizza:
        return Pizza(
            dough=self.dough,
            sauce=self.sauce,
            toppings=tuple(self.toppings)
        )


# Director
class PizzaDirector:

    @staticmethod
    def make_hawaiian(builder: PizzaBuilder) -> Pizza:
        return (
            builder
            .add("ham")
            .add("pineapple")
            .add("cheese")
            .build()
        )

    @staticmethod
    def make_vegetarian(builder: PizzaBuilder) -> Pizza:
        return (
            builder
            .add("tomatoes")
            .add("mushrooms")
            .add("olives")
            .build()
        )


def builder_example():
    print("\n========== BUILDER ==========")

    hawaiian = PizzaDirector.make_hawaiian(
        PizzaBuilder("thin", "tomato")
    )

    print("\nHawaiian pizza:")
    hawaiian.describe()

    vegetarian = PizzaDirector.make_vegetarian(
        PizzaBuilder("thick", "cream")
    )

    print("\nVegetarian pizza:")
    vegetarian.describe()


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    singleton_example()
    factory_method_example()
    abstract_factory_example()
    builder_example()
