from threads import EnergyThread, FormThread, TimeThread
from spells import (
    WeaveSpell,
    CutSpell,
    BindSpell,
    LegendaryWeaveSpell,
    CombinedSpell,
    Rarity,
    execute_all
)
from artifacts import CrystalCore, RuneMatrix
from caster import Caster


varna = Caster("Архимаг Варн", 200)
sel = Caster("Ученица Сел", 40)

energy_thread = EnergyThread("Energy", 120, 0.9, 50)
form_thread = FormThread("Form", 80, 0.8, "Sphere")
time_thread = TimeThread("Time", 60, 0.7, 10)

combined_thread = energy_thread + form_thread

print(combined_thread)

matrix = RuneMatrix(5)
core = CrystalCore()

varna.equip(matrix)
sel.equip(core)

sel.equip(matrix)

spell1 = WeaveSpell("Weave", 10, Rarity.COMMON)
spell2 = CutSpell("Cut", 15, Rarity.RARE, 0.3)
spell3 = BindSpell("Bind", 20, Rarity.RARE)
spell4 = LegendaryWeaveSpell("Legend", 40, Rarity.LEGENDARY)

varna.learn(spell4)
varna.learn(spell2)

sel.learn(spell1)
sel.learn(spell3)

print(varna.cast("Legend", "Сел"))
print(sel.cast("Weave", "Варн"))

combined = CombinedSpell("Combo", [spell1, spell2, spell3])

spells = [spell1, spell2, spell3, spell4, combined]

results = execute_all(spells, varna, "Тренировочная цель")

for r in results:
    print(r)

print("\n=== Итог ===")
print(varna.name, varna.energy, len(varna))
print(sel.name, sel.energy, len(sel))
print(varna.artifact)
print(sel.artifact)