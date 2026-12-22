"""Confere os 3 PDFs da prioridade 5."""
import re, pymupdf
from oito import *
P5 = OUT / "produto"
def le(f): d = pymupdf.open(P5 / f); return d, [p.get_text() for p in d]
for f, n, marca in (("lancheira-congelada.pdf", 40, "Do freezer para a lancheira"), ("freezer-airfryer.pdf", 30, "Do congelado à airfryer"), ("mais-8-planos.pdf", None, "Como reaquecer")):
    d, tx = le(f); k = sum("Modo de preparo" in t for t in tx); usadas = {rc.id for p in PL.values() for i_ in p.itens for rc, _ in i_}
    print(f, len(d), "páginas,", k, "receitas", "OK" if k == (n or len(usadas)) and sum(marca in t for t in tx) == k and sum("Como congelar" in t for t in tx) == k else "ERRADO", "| guia", any("Guia do Congelamento Seguro\n" in t and "USDA" in t for t in tx), "| marcadores", len(d.get_toc()), "| links quebrados", sum(1 for p in d for l in p.get_links() if l["kind"] in (1, 4) and not 0 <= l.get("page", 0) < len(d)))
    if n == 30: print("  com °C e min:", sum(bool(re.search(r"\d{3} °C\ntemperatura", t) and re.search(r"min\ntempo", t)) for t in tx if "Modo de preparo" in t))
    if n is None: print("  cardápios", sum("Cardápio dos 14 dias\n" in t and "Refeição planejada" in t for t in tx), "cronogramas", sum("Cronograma minuto a minuto\n" in t for t in tx), "listas", sum("Lista de compras por corredor\n" in t and "Uma coluna" in t for t in tx), "mapas", sum("Mapa do freezer\n" in t and "Ordem de consumo" in t for t in tx))
    for x in ["maionese", "alface", "rúcula", "ovo cozido", "nutricionista", "emagre", "seque ", "saud", "creme de leite", "requeij", "batata cozida", "fit", "detox"]:
        for i_, t in enumerate(tx):
            for m in re.finditer(x, t, re.I): print("   palavra", x, "p.", i_ + 1, "…", t[max(0, m.start()-40):m.end()+30].replace("\n", " "))
for p in PL.values():
    for w in (0, 1):
        assert p.ag[w]["dur"] <= p.horas * 60, (p.id, w); fl = "".join(rc.fl for rc, _ in p.itens[w])
        if p.id == "semgluten": assert "g" not in fl and "l" not in fl, fl
        if p.id == "vegetariano": assert "c" not in fl
print("planos:", len(PL), "dentro do tempo; sem glúten/lactose e vegetariano conferidos pelos ingredientes")
for p in PL.values(): print(" ", p.nome, [f"{a['dur']//60}h{a['dur']%60:02d}" for a in p.ag], "kcal/prot/carb médios", [round(sum(REC[a].nut[j]*REC[a].rende*m for dm in p.dom for a, m in dm[0])/(2*p.porcoes)) for j in (0, 1, 2)])
