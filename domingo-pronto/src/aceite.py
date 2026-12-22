"""Confere os critérios de aceite da prioridade 1 no próprio PDF."""
import sys, re, pymupdf, principal
from planos import *
d = pymupdf.open(OUT / "produto/domingo-pronto.pdf"); tx = [p.get_text() for p in d]; tudo = "\n".join(tx)
fontes = {f[3].split("+")[-1] for p in d for f in p.get_fonts()}; print("páginas", len(d), "fontes", sorted(fontes))
print("receitas no PDF:", sum(1 for t in tx if "Modo de preparo" in t), "| links internos:", sum(1 for p in d for l in p.get_links() if l["kind"] in (1, 4)), "| links do índice:", sum(len(d[i].get_links()) for i in range(1, 4)), "| marcadores:", len(d.get_toc()))
print("cronogramas:", len([1 for t in tx if "Cronograma minuto a minuto\n" in t]))
for p in PL.values():
    for w in (0, 1):
        a = p.ag[w]; A = sorted((x[0], x[1]) for x in a["blocos"] if x[3]); print(f"{p.nome} D{w+1}: porções {sum(REC[r].rende*m for r,m in p.dom[w][0])}/{p.porcoes} ativo somado {sum(b-c for c,b in A)} min, relógio {a['dur']} min, limite {p.horas*60}", "OK" if a["dur"] <= p.horas*60 else "ESTOURA")
        for rc, _ in p.itens[w]:
            f = max(x[1] for x in a["blocos"] if x[5] is rc); assert a["dur"] - f <= 120
proib = ["maionese", "alface", "rúcula", "ovo cozido", "nutricionista", "emagre", "peso ideal", "seque", "desinch", "creme de leite", "batata cozida"]
for x in proib:
    for i, t in enumerate(tx):
        for m in re.finditer(x, t, re.I): print("  palavra", x, "p.", i + 1, "…", t[max(0, m.start()-45):m.end()+35].replace("\n", " "))
