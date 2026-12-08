from ex0 import FlameFactory, AquaFactory, CreatureFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (
    BattleStrategy,
    NormalStrategy,
    AggressiveStrategy,
    DefensiveStrategy,
    InvalidStrategyError,
)

Opponent = tuple[CreatureFactory, BattleStrategy]


def run_tournament(opponents: list[Opponent]) -> None:
    print("*** Tournament ***")
    print(
        f"{len(opponents)}"
        " opponents involved"
    )
    print("")
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory1, strat1 = opponents[i]
            factory2, strat2 = opponents[j]

            c1 = factory1.create_base()
            c2 = factory2.create_base()

            print("")
            print("* Battle *")
            print(f"{c1.describe()}")
            print(" vs.")
            print(f"{c2.describe()}")
            print(" now fight!")
            try:
                strat1.act(c1)
                strat2.act(c2)
            except InvalidStrategyError as e:
                print(e)
                return


if __name__ == "__main__":
    # instances of strategies and fabrik
    normal = NormalStrategy()
    defensive = DefensiveStrategy()
    aggressive = AggressiveStrategy()

    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()
    healing_factory = HealingCreatureFactory()
    transform_factory = TransformCreatureFactory()

    print(" Tournament 0 (basic)")
    print("[ (Flameing+Normal), (Healing+Defensive) ]")
    run_tournament([
        (flame_factory, normal),
        (healing_factory, defensive),
    ])
    print("")
    print("Tournament 1 (error)")
    print("[ (Flameing+Aggressive), (Healing+Defensive) ]")
    run_tournament([
        (flame_factory, aggressive),
        (healing_factory, defensive),
    ])
    print("Tournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    run_tournament([
        (aqua_factory, normal),
        (healing_factory, defensive),
        (transform_factory, aggressive),
    ])
