import principal, pdf, json
from pdf import *
USADAS.update(REC)
P = [capa("Plano Freezer de 14 dias", "Cozinhe uma vez no domingo e tenha comida de verdade pronta a semana inteira.", ["4 planos", "8 domingos minuto a minuto", "60 receitas que congelam bem", "Lista de compras", "Mapa do freezer"]), indice(),
 page(f'<h2>Como usar em 3 passos</h2><div class="passos" style="margin-top:6mm"><div><b>Escolha o seu plano</b>Use o plano que o teste indicou ou qualquer um dos 4. Imprima as etiquetas e a lista de compras, ou abra no celular.</div><div><b>Siga o cronograma do domingo</b>Ele diz o que vai ao forno, ao fogão e à airfryer, e em que ordem. Você só acompanha o relógio.</div><div><b>Abra o freezer e siga o mapa</b>Cada pote tem o seu dia. Na noite anterior, passe para a geladeira, ou aqueça direto do congelado seguindo a receita.</div></div><h3>Qual plano é o meu?</h3><table>{"".join(f"<tr><td><b>{link_p}</b></td><td>{d}</td></tr>" for link_p,d in ((f"<a href=#p-{p.id}>{p.nome}</a>", f"{p.porcoes} {'marmitas' if p.id=='marmita' else 'porções'} por domingo, em cerca de {p.horas} h") for p in PL.values()))}</table><p style="margin-top:5mm"><b>Não tem airfryer?</b> Ela é opcional: a receita sempre traz o forno, o fogão ou o micro-ondas.</p>{NOTA}', "cr", "como", toc=(1, "Como usar em 3 passos")), pg_guia()]
for k, p in enumerate(PL.values(), 1): P += pgs_plano(p, k)
for c, nome in CATS.items():
    rs = [x for x in REC.values() if x.cat == c]
    P.append(page(f'<div class="k">Livro de receitas</div><h1 style="font-size:34pt">{nome}</h1><p style="font-size:14pt;margin:3mm 0 6mm">{len(rs)} receitas que congelam bem</p>' + "".join(f'<p style="font-size:13pt;border-bottom:.3mm solid var(--li);padding-bottom:2mm">{link(x.id)}</p>' for x in rs), "cr op", f"cat-{c}", toc=(1, f"{nome} ({len(rs)} receitas)")))
    P += [pg_receita(x) for x in rs]
info = gera(P, OUT / "produto/domingo-pronto.pdf", "Domingo Pronto - Plano Freezer de 14 dias")
json.dump(info["mapa"], open(SRC / "dados/mapa-principal.json", "w"))
