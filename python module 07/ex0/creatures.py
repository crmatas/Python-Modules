from .base import Creature


class Flameling(Creature):
    def __init__(self) -> None:
        super().__init__(name="Flameling", type="Fires")

    def attack(self) -> str:
        return "Flameling uses Ember!"


class Pyrodon(Creature):
    def __init__(self) -> None:
        super().__init__(name="Pyrodon", type="Fires/Flying")

    def attack(self) -> str:
        return "Pyrodon uses Flamethrower!"


class Aquabub(Creature):
    def __init__(self) -> None:
        super().__init__(name="Aquabub", type="Water")

    def attack(self) -> str:
        return "Aquabub uses Water Gun!"


class Torragon(Creature):
    def __init__(self) -> None:
        super().__init__(name="Torragon", type="Water")

    def attack(self) -> str:
        return "Torragon uses Hydro Pump!"
