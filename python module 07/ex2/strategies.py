from abc import ABC, abstractmethod
from ex0 import Creature
from ex1 import HealCapability, TransformCapability
from .exceptions import InvalidStrategyError


class BattleStrategy(ABC):
    def __init__(self) -> None:
        self = self

    @abstractmethod
    def act(self, creature: Creature) -> None:
        """execute the acctions of the strategy in combat"""
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        """returns True if the creature is compatible with
        the strategy"""
        pass


class NormalStrategy(BattleStrategy):
    """can be use by any creature,
    use the method attack"""

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Battle error, Aborting tournament: Invalid Creature"
                f"'{creature._name}'for this normal strategy"
            )
        print(creature.attack())

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)


class AggressiveStrategy(BattleStrategy):

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Battle error, Aborting tournament: Invalid Creature"
                f" '{creature._name}' for this aggressive strategy"
            )
        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)


class DefensiveStrategy(BattleStrategy):

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Battle error, Aborting tournament: Invalid Creature"
                f"'{creature._name}' for this defensive strategy"
            )
        if isinstance(creature, HealCapability):
            print(creature.attack())
            print(creature.heal())

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)
