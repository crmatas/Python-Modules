from .capability import HealCapability, TransformCapability
from ex0.creatures import Creature


class Sproutling(HealCapability, Creature):
    def __init__(self) -> None:
        # Direct call to the parent class.
        Creature.__init__(
           self,
           name="Sproutling",
           type="Grass type"
        )
        HealCapability.__init__(self)

    def heal(self) -> str:
        return "Sproutling heals itself for a small amount"

    def attack(self) -> str:
        return "Sproutling uses Vine Whip!"


class Bloomelle(HealCapability, Creature):
    def __init__(self) -> None:
        Creature.__init__(
           self,
           name="Bloomelle",
           type="Grass/Fairy type"
        )
        HealCapability.__init__(self)

    def heal(self) -> str:
        return "Bloomelle heals itself and others for a large amount"

    def attack(self) -> str:
        return "Bloomelle uses Petal Dance!"


class Shiftling(TransformCapability, Creature):
    def __init__(self) -> None:
        Creature.__init__(
           self,
           name="Shiftling",
           type="Normal type"
        )
        TransformCapability.__init__(self)

    def transform(self) -> str:
        self.is_transfomed = True
        return "Shiftling shifts into a sharper form!"

    def revert(self) -> str:
        self.is_transfomed = False
        return "Shiftling returns to normal."

    def attack(self) -> str:
        if self.is_transfomed:
            return "Shiftling performs a boosted strike!"
        return "Shiftling attacks normally."


class Morphagon(TransformCapability, Creature):
    def __init__(self) -> None:
        Creature.__init__(
           self,
           name="Morphagon",
           type="Normal/Dragon type"
        )
        TransformCapability.__init__(self)

    def transform(self) -> str:
        self.is_transfomed = True
        return "Morphagon morphs into a dragonic battle form!"

    def revert(self) -> str:
        self.is_transfomed = False
        return "Morphagon stabilized its form."

    def attack(self) -> str:
        if self.is_transfomed:
            return "Morphagon unleashes a devastating morph strike!"
        return "Morphagon attacks normally."
