from abc import ABC, abstractmethod


# Базовый класс всех игровых объектов
class GameObject(ABC):
    def __init__(self, name: str, x: int, y: int, id: int):
        self._id = id
        self._name = name
        self._x = x
        self._y = y

    def getId(self) -> int:
        return self._id

    def getName(self) -> str:
        return self._name

    def getX(self) -> int:
        return self._x

    def getY(self) -> int:
        return self._y


# Интерфейс атакующих объектов
class Attacker(ABC):
    @abstractmethod
    def attack(self, unit: "Unit") -> None:
        pass


# Интерфейс передвижения
class Moveable(ABC):
    @abstractmethod
    def move(self, x: int, y: int) -> None:
        pass


# Базовый класс юнитов
class Unit(GameObject):
    def __init__(
        self,
        name: str,
        x: int,
        y: int,
        hp: float,
        id: int
    ):
        super().__init__(name, x, y, id)

        if hp <= 0:
            raise ValueError("Здоровье должно быть больше нуля")

        self._hp = float(hp)

    def isAlive(self) -> bool:
        return self._hp > 0

    def getHp(self) -> float:
        return self._hp

    def receiveDamage(self, damage: float) -> None:
        if damage < 0:
            raise ValueError("Урон не может быть отрицательным")

        self._hp = max(0.0, self._hp - damage)


# Базовый класс построек
class Building(GameObject):
    def __init__(
        self,
        name: str,
        x: int,
        y: int,
        id: int,
        built: bool = False
    ):
        super().__init__(name, x, y, id)
        self._built = built

    def isBuilt(self) -> bool:
        return self._built


# Лучник: юнит, который атакует и перемещается
class Archer(Unit, Attacker, Moveable):
    def __init__(self, name: str, x: int, y: int, id: int):
        super().__init__(name, x, y, hp=100, id=id)
        self._damage = 25.0

    def attack(self, unit: Unit) -> None:
        if not self.isAlive():
            raise ValueError("Мёртвый лучник не может атаковать")

        if not unit.isAlive():
            raise ValueError("Нельзя атаковать мёртвый юнит")

        unit.receiveDamage(self._damage)

    def move(self, x: int, y: int) -> None:
        if not self.isAlive():
            raise ValueError("Мёртвый лучник не может двигаться")

        self._x = x
        self._y = y


# Крепость: постройка, которая атакует
class Fort(Building, Attacker):
    def __init__(self, name: str, x: int, y: int, id: int):
        super().__init__(name, x, y, id=id, built=True)
        self._damage = 50.0

    def attack(self, unit: Unit) -> None:
        if not self.isBuilt():
            raise ValueError("Нельзя атаковать из недостроенной крепости")

        if not unit.isAlive():
            raise ValueError("Нельзя атаковать мёртвый юнит")

        unit.receiveDamage(self._damage)


# Дом на колёсах: постройка, которая перемещается
class MobileHouse(Building, Moveable):
    def __init__(self, name: str, x: int, y: int, id: int):
        super().__init__(name, x, y, id=id, built=True)

    def move(self, x: int, y: int) -> None:
        if not self.isBuilt():
            raise ValueError("Нельзя перемещать недостроенный дом")

        self._x = x
        self._y = y


# Проверка работы классов
if __name__ == "__main__":
    archer = Archer("Лучник", 2, 3, id=1)
    fort = Fort("Крепость", 5, 5, id=2)
    house = MobileHouse("Дом на колёсах", 1, 1, id=3)

    print("Имя лучника:", archer.getName())
    print("ID лучника:", archer.getId())
    print("Здоровье лучника:", archer.getHp())

    fort.attack(archer)
    print("Здоровье после выстрела крепости:", archer.getHp())

    archer.move(4, 6)
    print("Новая позиция лучника:", archer.getX(), archer.getY())

    house.move(3, 4)
    print("Новая позиция дома:", house.getX(), house.getY())

    print("Крепость построена:", fort.isBuilt())
    print("Лучник жив:", archer.isAlive())
