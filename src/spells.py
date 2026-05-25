from abc import ABC, abstractmethod
from enum import Enum


class Rarity(Enum):
    COMMON = 1
    RARE = 2
    LEGENDARY = 3


class Spell(ABC):
    def __init__(self, name, cost, rarity):
        self.name = name
        self.cost = cost
        self.rarity = rarity

    @abstractmethod
    def cast(self, caster, target):
        pass

    @abstractmethod
    def describe(self):
        pass

    def __gt__(self, other):
        return self.rarity.value > other.rarity.value


class WeaveSpell(Spell):
    def cast(self, caster, target):
        caster.energy -= self.cost
        return f"{caster.name} creates weave around {target}"

    def describe(self):
        return "Creates magical weave"


class CutSpell(Spell):
    def __init__(self, name, cost, rarity, severity):
        super().__init__(name, cost, rarity)
        self.severity = severity

    def cast(self, caster, target):
        caster.energy -= self.cost
        return f"{target} loses stability by {self.severity}"

    def describe(self):
        return "Cuts thread stability"


class BindSpell(Spell):
    def cast(self, caster, target):
        caster.energy -= self.cost
        return f"{target} is permanently bound"

    def describe(self):
        return "Binding spell"


class LegendaryWeaveSpell(WeaveSpell):
    def cast(self, caster, target):
        base = super().cast(caster, target)
        return f"{base} with legendary amplification"

    def describe(self):
        return "Legendary weave spell"


class CombinedSpell(Spell):
    def __init__(self, name, spells):
        super().__init__(name, 0, Rarity.LEGENDARY)
        self.spells = spells

    def cast(self, caster, target):
        results = []
        for spell in self.spells:
            results.append(spell.cast(caster, target))
        return "\n".join(results)

    def describe(self):
        return "Combined spell collection"


def execute_all(spells, caster, target):
    results = []
    for spell in spells:
        results.append(spell.cast(caster, target))
    return results


print(LegendaryWeaveSpell.__mro__)