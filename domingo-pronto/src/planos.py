"""Planos: por domingo, pratos principais [(id, mult)], acompanhamentos [(id, mult)] e quem acompanha quem."""
import receitas60
from base import *
class Plano:
    def __init__(s, id, nome, sub, pessoas, refeicao, porcoes, horas, dias, dom, comb, livre="", obs="", quando=None):
        s.id, s.nome, s.sub, s.pessoas, s.refeicao, s.porcoes, s.horas, s.dias, s.dom, s.comb, s.livre, s.obs = id, nome, sub, pessoas, refeicao, porcoes, horas, dias, dom, comb, livre, obs
        s.quando = list(quando or range(dias)); s.ag, s.menu, s.itens = [], [], []
        for w, (mains, sides) in enumerate(dom):
            itens = [(REC[a], m) for a, m in mains + sides]
            P = sum(REC[a].rende * m for a, m in mains); assert P == porcoes, (id, w, P)
            ag = agenda(itens, horas * 60); ag["dur_total"] = ag["dur"]; ag["ativo_total"] = ag["ativo"]
            s.ag.append(ag); s.itens.append(itens)
            s.menu.append(s.cardapio(mains, sides))
    def cardapio(s, mains, sides):
        if s.id == "marmita" or s.comb.get("*") == "par":  # duas pessoas, duas marmitas diferentes por dia, alternando
            a, b = [x for x, _ in mains]; s.uso = getattr(s, "uso", []) + [{}]
            return [(a, b) if d % 2 == 0 else (b, a) for d in range(s.dias)]
        rest = {a: REC[a].rende * m // s.pessoas for a, m in mains}
        for a, m in mains: assert (REC[a].rende * m) % s.pessoas == 0, a
        assert sum(rest.values()) == s.dias, (s.id, rest)
        val = {a: (0 if "1 mês" in REC[a].val else 1) for a in rest}; out = []; ant = None
        tot = dict(rest)
        while sum(rest.values()):
            op = [a for a in rest if rest[a] and a != ant] or [a for a in rest if rest[a]]
            a = min(op, key=lambda a: (-(rest[a] / tot[a]) , val[a])); out.append(a); rest[a] -= 1; ant = a
        # acompanhamentos: conferir porções
        uso = {}
        for a in out:
            for x in s.comb.get(a, "").split("+"):
                x = x.strip()
                if x in REC: uso[x] = uso.get(x, 0) + s.pessoas
        for k, u in uso.items():
            tem = sum(REC[k].rende * m for z, m in sides if z == k); assert tem >= u, (s.id, k, tem, u)
        s.uso = getattr(s, "uso", []) + [uso]
        return [(a,) for a in out]
PL = {}
def plano(*a, **k): p = Plano(*a, **k); PL[p.id] = p; return p
