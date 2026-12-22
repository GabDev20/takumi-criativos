"""Order bumps e upsell: python bumps.py lancheira|airfryer|planos"""
import sys
from pdf import *
q = sys.argv[1]
def livro(recs, cats):
    o = []
    for c in cats:
        rs = [x for x in recs if x.cat == c]
        o.append(page(f'<div class="k">Receitas</div><h1 style="font-size:34pt">{CATS[c]}</h1><p style="font-size:14pt;margin:3mm 0 6mm">{len(rs)} receita{'s' * (len(rs) > 1)}</p>' + "".join(f'<p style="font-size:{13 if len(rs) < 17 else 11}pt;margin-bottom:{2.5 if len(rs) < 17 else 1.6}mm;border-bottom:.3mm solid var(--li);padding-bottom:{2 if len(rs) < 17 else 1.4}mm">{link(x.id)}</p>' for x in rs), "cr op", f"cat-{c}", toc=(1, f"{CATS[c]} ({len(rs)} receita{'s' * (len(rs) > 1)})")))
        o += [pg_receita(x) for x in rs]
    return o
passos3 = lambda *p: '<div class="passos" style="margin-top:6mm">' + "".join(f"<div><b>{a}</b>{b}</div>" for a, b in p) + "</div>"
tab = lambda cab, ls: '<table class="flow"><tr>' + "".join(f"<th>{c}</th>" for c in cab) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in ls) + "</table>"
if q == "lancheira":
    from lanches import LAN; USADAS.update(x.id for x in LAN)
    n = lambda k: link("l-" + k)
    sal = "esfiha-frango m-queijo-cenoura misto bolinho-graobico mini-pizza frango-ricota m-brocolis empadinha wrap-feijao bolinha-batatadoce m-frango-milho mini-burger tortinha-espinafre wrap-frango enrolado-queijo m-presunto-ervilha quesadilla-abobora pastel-assado m-abobrinha coxinha-mandioquinha".split()
    fru = ["maçã", "uva cortada em 4", "mexerica", "banana", "melancia em cubos"]
    P = [capa("Lancheira Congelada", "40 lanches que vão do freezer para a escola e para o trabalho.", ["12 salgados assados", "8 bolinhos", "10 muffins", "10 sanduíches e wraps", "4 semanas de ideias"]), indice(),
     page("<h2>Como usar em 3 passos</h2>" + passos3(("Faça 2 receitas por vez", "Um salgado e um doce no mesmo dia já rendem de 20 a 40 lanches."), ("Congele um a um", "Cada lanche embrulhado e com etiqueta. Assim você tira só o que vai usar."), ("Monte a lancheira", "Um lanche do freezer, uma fruta fresca e água. Os salgados vão para a geladeira na noite anterior.")) +
      '<div class="box gelo"><b>Regra da bolsa térmica:</b> lanche com carne, frango, peixe, queijo ou ovo vai em bolsa térmica com gelo reutilizável. Sem gelo, ele não pode passar de 2 horas fora da geladeira (1 hora em dia muito quente). Bolinhos e muffins doces, já assados, podem ir sem gelo.</div><div class="box"><b>Na escola:</b> confira a regra sobre amendoim e castanhas. Para crianças pequenas, corte uva e outras frutas redondas em 4, no comprimento.</div>' + NOTA, "cr", "como", toc=(1, "Como usar em 3 passos")),
     page('<div class="k">Antes de inventar</div><h2>O que congela e o que não congela</h2>' + tab(("Congela bem", "Não congela bem", "Troque por"), [
      ("Pão de forma, bisnaguinha, tortilha e pão francês", "Pão já recheado com molho aguado", "Recheio seco e frio, embrulhado sem ar"),
      ("Frango, carne e atum desfiados ou moídos", "Maionese: separa e solta óleo", "Ricota amassada com azeite"),
      ("Ovo batido: muffin, omelete, mexido bem firme", "Ovo cozido inteiro: a clara fica borrachuda", "Muffin salgado ou ovo mexido"),
      ("Queijo muçarela, minas padrão e parmesão", "Requeijão e queijos cremosos: ficam arenosos", "Muçarela ralada"),
      ("Cenoura ralada, milho, ervilha, espinafre espremido", "Alface, rúcula, pepino e tomate cru em rodelas", "Leve à parte, frescos, no dia"),
      ("Massa assada: esfiha, empadinha, torta e pizza", "Fritura: amolece ao descongelar", "Assado no forno ou na airfryer"),
      ("Bolinhos e muffins sem cobertura", "Bolo com chantili ou creme", "Fruta ou chocolate dentro da massa"),
      ("Banana amassada, frutas vermelhas, maçã assada na massa", "Fruta crua em pedaços para comer pura", "Fruta fresca do dia")]), id="congela", toc=(1, "O que congela e o que não congela")),
     page('<div class="k">Para não pensar</div><h2>4 semanas de lancheira</h2><p class="sm">Vinte dias, vinte lanches. Troque a fruta pela que estiver na época.</p>' + tab(("Dia", "Do freezer", "Fresco"), [(f'<span style="white-space:nowrap"><b>Semana {k//5+1}</b> · {DS[k%5].lower()}</span>', n(x), fru[(k + k // 5) % 5]) for k, x in enumerate(sal)]) + '<p class="sm" style="margin-top:3mm">Quer um doce no lugar? Qualquer bolinho ou muffin doce pode ir congelado de manhã.</p>', id="semanas", toc=(1, "4 semanas de lancheira")), pg_guia()]
    gera(P + livro(LAN, ["lsalg", "lbol", "lmuf", "lsan"]), OUT / "produto/lancheira-congelada.pdf", "Lancheira Congelada")
elif q == "airfryer":
    from airfryer30 import AIR; USADAS.update(x.id for x in AIR); cats = ["afr", "aca", "ape", "ave", "apt"]
    P = [capa("Do Freezer para a Airfryer", "30 receitas que saem congeladas do freezer e vão direto para o cesto, com tempo e temperatura.", ["8 de frango", "6 de carne", "4 de peixe", "7 de legumes e acompanhamentos", "5 petiscos e pães"]), indice(),
     page("<h2>Como usar em 3 passos</h2>" + passos3(("Congele separado", "Duas horas na bandeja, sem encostar um no outro. Só depois junte no saco."), ("Aqueça o cesto", "Três minutos vazio, na temperatura da receita. Não descongele antes."), ("Uma camada só", "Cesto cheio cozinha no vapor e não doura. Faça em duas levas.")) +
      '<div class="box gelo"><b>Confira o ponto na primeira vez.</b> Airfryers variam: comece pelo tempo menor. Carne, frango e peixe precisam ficar quentes por inteiro e sem partes cruas. Com termômetro: 74 °C no meio para frango e recheados, 71 °C para carne moída, 63 °C para peixe e para cortes inteiros de carne.</div><p><b>Papel na airfryer?</b> Só com comida em cima, para não voar e encostar na resistência.</p>' + NOTA, "cr", "como", toc=(1, "Como usar em 3 passos")),
     page('<div class="k">Imprima e cole na geladeira</div><h2>Tabela de tempo e temperatura</h2><p class="sm">Tudo direto do congelado, com o cesto preaquecido por 3 min.</p>' + '<style>#tabela td{padding:.6mm 2mm;font-size:10.5pt;line-height:1.25}#tabela .cor{padding-top:2mm;font-size:12pt}</style><table class="flow"><tr><th>Receita</th><th>Temperatura</th><th>Tempo</th></tr>' + "".join(f'<tr><td class="cor" colspan=3>{CATS[c]}</td></tr>' + "".join(f'<tr><td>{link(x.id)}</td><td><b>{x.air[0]} °C</b></td><td><b>{x.air[1]} min</b></td></tr>' for x in AIR if x.cat == c) for c in cats) + "</table>", id="tabela", toc=(1, "Tabela de tempo e temperatura")), pg_guia()]
    gera(P + livro(AIR, cats), OUT / "produto/freezer-airfryer.pdf", "Do Freezer para a Airfryer")
else:
    from oito import *
    us = []
    for p in PL.values():
        for w in (0, 1):
            for rc, _ in p.itens[w]:
                if rc not in us: us.append(rc)
    USADAS.update(x.id for x in us); novas = [x for x in us if x.cat == "extra"]
    print(len(us), "receitas,", len(novas), "novas; sem uso:", [k for k in REC if k[:2] == "x-" and REC[k] not in us])
    P = [capa("+8 Planos de 14 dias", "Mais 16 domingos prontos para não repetir o cardápio.", ["8 planos", "16 domingos minuto a minuto", f"{len(novas)} receitas novas", "Lista de compras", "Mapa do freezer"]), indice(),
     page("<h2>Escolha o próximo plano</h2><p>Mesmo formato do seu plano principal: cardápio, cronograma, lista de compras e mapa do freezer. Todas as receitas usadas estão no fim deste arquivo.</p>" + tab(("Plano", "Por domingo", "Tempo"), [(f'<b><a href="#p-{p.id}">{p.nome}</a></b><br><span class="sm">{esc(p.sub[0].upper()+p.sub[1:])}</span>', f"{p.porcoes} porções", f"cerca de {p.horas}&nbsp;h") for p in PL.values()]) + '<p style="margin-top:4mm"><b>Pode misturar.</b> Faça o domingo 1 de um plano e o domingo 2 de outro: cada domingo é completo.</p>' + NOTA, "cr", "como", toc=(1, "Escolha o próximo plano")), pg_guia()]
    for k, p in enumerate(PL.values(), 1): P += pgs_plano(p, k)
    CATS.update(extra="Receitas novas")
    gera(P + livro(us, ["extra"] + [c for c in CATS if c != "extra" and any(x.cat == c for x in us)]), OUT / "produto/mais-8-planos.pdf", "+8 Planos de 14 dias")
