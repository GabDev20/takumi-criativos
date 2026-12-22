import receitas60, collections
from base import *
c=collections.Counter(x.cat for x in REC.values()); print(len(REC),dict(c))
for x in REC.values(): print(f"{x.id:20} r{x.rende:<3} at{x.ativo:<3} tot{x.total:<3} {x.nut[0]:4.0f}kcal P{x.nut[1]:3.0f} C{x.nut[2]:3.0f} G{x.nut[3]:3.0f} {x.peso:4.0f}g {'SG' if x.sg else '  '} {'SL' if x.sl else '  '} {'veg' if x.veg else ''}")
