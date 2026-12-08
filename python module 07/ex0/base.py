from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(
        self,
        name: str,
        type: str,
    ) -> None:

        self._name = name
        self._type = type
        self.is_transfomed = False

    @abstractmethod
    def attack(self) -> str:
        if self.is_transfomed:
            return ("")
        return ("")

    def describe(self) -> str:
        return f"{self._name} is a {self._type} Creature."


class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature:
        pass

    @abstractmethod
    def create_evolved(self) -> Creature:
        pass
