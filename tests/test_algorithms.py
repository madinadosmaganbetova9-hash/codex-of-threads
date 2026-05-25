import pytest

from src.threads import Thread
from src.caster import Caster
from src.spells import WeaveSpell, Rarity


# ---------- THREAD TESTS ----------

def test_thread_valid():
    t = Thread("A", 100, 0.5)
    assert t.frequency == 100
    assert t.stability == 0.5
    assert t.name == "A"


def test_thread_invalid_frequency():
    with pytest.raises(ValueError):
        Thread("A", -1, 0.5)


def test_thread_invalid_stability():
    with pytest.raises(ValueError):
        Thread("A", 100, 2)


def test_thread_str_repr():
    t = Thread("A", 100, 0.5)
    assert "A" in str(t)


# ---------- CASTER TESTS ----------

def test_caster_learn_spell():
    caster = Caster("Mage", 100)
    spell = WeaveSpell("Fire", 10, Rarity.COMMON)

    caster.learn(spell)

    assert len(caster) == 1


def test_caster_forget_spell():
    caster = Caster("Mage", 100)
    spell = WeaveSpell("Fire", 10, Rarity.COMMON)

    caster.learn(spell)
    caster.forget("Fire")

    assert len(caster) == 0


# ---------- SPELL CAST TEST ----------

def test_spell_cast():
    caster = Caster("Mage", 100)
    spell = WeaveSpell("Fire", 10, Rarity.COMMON)

    caster.learn(spell)

    result = caster.cast("Fire", "Enemy")

    assert "Enemy" in result
    assert caster.energy == 90