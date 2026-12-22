import principal
from pdf import *
E1 = lambda n="", s="": f'<div class="et"><div class="nm">{esc(n) if n else "<i>Nome</i>"}</div><div class="l"><i>Preparo</i><u></u></div><div class="l"><i>Consumir até</i><u></u></div><small>{esc(s) or "&nbsp;"}</small></div>'
X = """<style>.eg{display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:34.5mm;gap:0}.et{border:.25mm dashed #b9ae9e;padding:3mm 3.5mm;display:flex;flex-direction:column;border-top:1.8mm solid var(--to)}.et .nm{font:800 10pt/1.2 Poppins;height:12mm;flex:none;overflow:hidden;border-bottom:.3mm solid var(--ti)}.et i{font:500 9.5pt Inter;color:var(--mu)}.et .l{display:flex;align-items:flex-end;gap:2mm;height:6mm;flex:none}.et u{flex:1;border-bottom:.3mm solid var(--ti);text-decoration:none}.et small{font:600 8.5pt Inter;color:var(--mu);margin-top:1mm}</style>"""
def folha(t, sub, ls): 
    return f'<section class="page" style="padding:11mm 12mm 14mm"><h2 style="font-size:15pt;margin-bottom:1mm">{t}</h2><p class="sm" style="margin-bottom:3mm">{sub}</p><div class="eg">{"".join(ls)}</div><div class="pe"><span>Domingo Pronto</span><span class="n"></span></div></section>'
P = [X + folha("Etiquetas em branco", "Imprima em papel adesivo ou papel comum e cole com fita. Escreva com caneta permanente.", [E1()] * 21)]
for p in PL.values():
    for w in (0, 1):
        ls = []
        for d, it in enumerate(p.menu[w]):
            for x in it:
                n = p.pessoas if p.id != "marmita" else 1
                if n <= 2: ls += [E1(REC[x].nome, f"Dia {w*7+d+1} · freezer: {REC[x].val}")] * n
                else: ls += [E1(REC[x].nome, f"Dia {w*7+d+1} · {n} porções · freezer: {REC[x].val}")]
        for rc, m in p.itens[w]:
            if rc.id not in dict(p.dom[w][0]): ls += [E1(rc.nome, f"Acompanhamento · freezer: {rc.val}")] * 3
        ls = ls[:21]; ls += [E1()] * (21 - len(ls))
        P.append(folha(f"{p.nome} · domingo {w+1}", "Já com o nome e o dia de cada pote. É só escrever as datas.", ls))
gera(P, OUT / "produto/etiquetas.pdf", "Domingo Pronto - Etiquetas do freezer")
