"""Gera out/quiz, out/acesso e out/upsell. Pixel, UTM e tracker vêm de kit-natal/out/lovable/index.html."""
import json, re, shutil, sys
import principal; from planos import *; from pdf import FREEZER
from PIL import Image
KN = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
scr = re.findall(r"<script.*?</script>", KN, re.S); px, utm, ck = scr[0], next(s for s in scr if "window.location.search" in s), next(s for s in scr if "tracker.js" in s)
ns = re.search(r"<noscript>.*?</noscript>", KN, re.S)[0]
# Pixel: base, init e PageView iguais ao original. Os dois eventos levavam nome e valor do Kit Natal: trocados pelos do Domingo Pronto
# (ViewContent sai no resultado do quiz, como pede o CODEX.md).
ls = px.split("\n"); base = [l for l in ls if "ViewContent" not in l]; px2 = "\n".join(base).replace("19.90", "24.90")
assert "fbq('init','1579712183467308');" in px2 and "fbq('track','PageView');" in px2 and "InitiateCheckout" in px2 and "Kit Natal" not in px2
# UTM: linhas de repasse sem alteração (o resto do script era a faixa de datas do Kit Natal)
u = utm.split("\n"); utm2 = "\n".join([u[0], u[1]] + [l for l in u if l.startswith("var q=") or l.startswith("if(q)")] + u[-2:]); assert utm2.count("pay.cakto") == 1
NOME = dict(casal="Casal/Sozinho", familia="Família", marmita="Marmita do trabalho", leve="Jantar leve"); D = {}
for p in PL.values():
    m = []
    for w in (0, 1):
        for d in range(7):
            if d >= p.dias: m.append([p.livre.split(":")[0].rstrip("."), ""]); continue
            it = p.menu[w][d]
            if len(it) == 2: m.append([REC[it[0]].nome, "ou " + REC[it[1]].nome[0].lower() + REC[it[1]].nome[1:]]); continue
            l = [REC[x.strip()].nome.lower() if x.strip() in REC else x.strip() for x in p.comb.get(it[0], "").split("+") if x.strip()]
            m.append([REC[it[0]].nome, "com " + " e ".join(l) if l else ""])
    c = compra(p.itens[0]); l = [f"{ING[k]['nome'].split('|')[0].capitalize()} · {fmtc(k, g)}" for k, g in c.items() if ING[k]["compra"] != "gosto"][:6]
    D[p.id] = dict(n=NOME[p.id], p=f"{p.porcoes} {'marmitas' if p.id=='marmita' else 'porções'}", h=p.horas, m=m, l=l)
q = OUT / "quiz"; (q / "img").mkdir(parents=True, exist_ok=True)
for n in ("cronograma", "receita", "lista-de-compras"): Image.open(OUT / f"produto/previa/{n}.png").resize((630, 891), Image.LANCZOS).save(q / f"img/{n}.webp", quality=80, method=6)
fz = re.search(r"<svg[^>]*>(.*)</svg>", FREEZER, re.S)[1]
h = (SRC / "quiz.tpl.html").read_text(encoding="utf-8")
for a, b in (("<!--PIXEL-->", px2), ("<!--NOSCRIPT-->", ns), ("<!--FREEZER-->", fz), ("/*DADOS*/", json.dumps(D, ensure_ascii=False, separators=(",", ":"))), ("<!--UTM-->", utm2), ("<!--CAKTO-->", ck)): assert a in h; h = h.replace(a, b)
(q / "index.html").write_text(h, encoding="utf-8", newline="\n"); print("quiz", len(h.encode()) // 1024, "KB")
# ---------- acesso e upsell
CSS = """:root{--cr:#FFF8EE;--ti:#1E2A2F;--to:#C9441F;--sa:#5E8B6A;--li:#EADFCF;--mu:#5D676B}*{margin:0;padding:0;box-sizing:border-box}body{background:var(--cr);color:var(--ti);font:17px/1.55 Inter,system-ui,sans-serif}.w{max-width:32rem;margin:0 auto;padding:36px 18px 60px}.k{font-weight:700;color:var(--to);margin-bottom:6px}h1{font:800 31px/1.18 Poppins,sans-serif;letter-spacing:-.01em;text-wrap:balance;margin-bottom:14px}h2{font:800 21px/1.25 Poppins,sans-serif;margin:32px 0 10px}p{margin-bottom:12px}.f{background:#fff;border-radius:18px;padding:18px;margin-bottom:12px}.f b{font:800 18px/1.3 Poppins,sans-serif;display:block}.f span{color:var(--mu);font-size:15px}.bt{display:block;background:#E8613C;color:#fff;text-decoration:none;text-align:center;font:800 17px/1.2 Poppins,sans-serif;border-radius:14px;padding:17px 12px;margin-top:14px}.bt:focus-visible,a:focus-visible{outline:3px solid var(--sa);outline-offset:2px}.sm{font-size:14px;color:var(--mu)}ol,ul{padding-left:22px}li{margin-bottom:8px}.pr{font:800 44px/1.1 Poppins,sans-serif;margin:6px 0}.nao{display:block;text-align:center;color:var(--ti);padding:16px;margin-top:10px}"""
def pg(t, corpo): return f'<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{t}</title>\n<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Poppins:wght@800&display=swap" rel="stylesheet">\n<style>{CSS}</style></head>\n<body><main class="w">\n{corpo}\n</main></body></html>\n'
arq = lambda n, d, f, b: f'<div class="f"><b>{n}</b><span>{d}</span><a class="bt" href="arquivos/{f}" download>{b}</a></div>'
fim = '<h2>Precisa de ajuda?</h2><p>Responda o e-mail da sua compra. Você tem 7 dias de garantia.</p><p class="sm">Dica: salve esta página nos favoritos ou baixe os arquivos no celular. Plano de organização de refeições. Não substitui orientação de nutricionista ou médico.</p>'
AC = {
 "acesso": ("Domingo Pronto: seus arquivos", '<p class="k">Compra confirmada</p><h1>Seu Domingo Pronto está aqui</h1><p>Baixe os 3 arquivos e comece pela página “Como usar em 3 passos”.</p>' + arq("Domingo Pronto (PDF)", "Os 4 planos de 14 dias, os cronogramas, as listas de compras, os mapas do freezer, as 60 receitas e o Guia do Congelamento Seguro.", "domingo-pronto.pdf", "Baixar o plano") + arq("Etiquetas (PDF)", "Folhas A4 para imprimir: nome, data de preparo e consumir até.", "etiquetas.pdf", "Baixar as etiquetas") + arq("Planilha “Quanto eu economizo”", "Abre no Excel. No Google Planilhas: Arquivo, Importar, Enviar.", "planilha-economia.xlsx", "Baixar a planilha") + '<h2>Por onde começar</h2><ol><li>Abra o PDF e escolha o plano que o teste indicou.</li><li>Faça a lista de compras do Domingo 1.</li><li>No domingo, siga o cronograma pelo relógio.</li></ol>'),
 "acesso-lancheira": ("Lancheira Congelada: seu arquivo", '<p class="k">Compra confirmada</p><h1>Sua Lancheira Congelada está aqui</h1>' + arq("Lancheira Congelada (PDF)", "40 lanches que vão do freezer para a lancheira, com o que congela e o que não congela.", "lancheira-congelada.pdf", "Baixar a Lancheira")),
 "acesso-airfryer": ("Do Freezer para a Airfryer: seu arquivo", '<p class="k">Compra confirmada</p><h1>Do Freezer para a Airfryer está aqui</h1>' + arq("Do Freezer para a Airfryer (PDF)", "30 receitas para sair do freezer direto para a airfryer, com tempo e temperatura.", "freezer-airfryer.pdf", "Baixar as receitas")),
 "acesso-8-planos": ("+8 Planos de 14 dias: seu arquivo", '<p class="k">Compra confirmada</p><h1>Seus 8 planos novos estão aqui</h1>' + arq("+8 Planos de 14 dias (PDF)", "Low carb, vegetariano, sem glúten e sem lactose, econômico, proteico (treino), sopas para o inverno, verão leve, festas e fim de semana.", "mais-8-planos.pdf", "Baixar os 8 planos") + '<p class="sm">Seu Domingo Pronto também está liberado: <a href="acesso">abrir os arquivos do plano principal</a>.</p>')}
a = OUT / "acesso"; (a / "arquivos").mkdir(parents=True, exist_ok=True)
for n, (t, c) in AC.items(): (a / f"{n}.html").write_text(pg(t, c + fim), encoding="utf-8", newline="\n")
for f in ("domingo-pronto.pdf", "etiquetas.pdf", "planilha-economia.xlsx", "lancheira-congelada.pdf", "freezer-airfryer.pdf", "mais-8-planos.pdf"):
    if (OUT / "produto" / f).exists(): shutil.copy(OUT / "produto" / f, a / "arquivos" / f)
    else: print("falta", f)
up = OUT / "upsell"; up.mkdir(exist_ok=True)
L = ["Low carb", "Vegetariano", "Sem glúten e sem lactose", "Econômico", "Proteico (treino)", "Sopas para o inverno", "Verão leve", "Festas e fim de semana"]
(up / "index.html").write_text(pg("+8 Planos de 14 dias", f'''<p class="k">Sua compra do Domingo Pronto foi confirmada</p>
<h1>Quer mais 8 planos de 14 dias para não repetir o cardápio?</h1>
<p>O mesmo formato do seu plano: cardápio dos 14 dias, 2 domingos minuto a minuto, lista de compras por corredor e mapa do freezer.</p>
<div class="f"><b>Os 8 planos</b><ul style="margin-top:10px">{"".join(f"<li>{x}</li>" for x in L)}</ul></div>
<div class="f" style="text-align:center"><span>+8 Planos de 14 dias, pagamento único</span><div class="pr">R$ 29,90</div>
<cakto-upsell-buttons> <cakto-upsell-accept bg-color="#e8613cff" text-color="#000000" upsell-accept-url="https://egk-7d2294.lovable.app/domingo-pronto/acesso-8-planos" offer-id="4w4ubq6" offer-type="upsell" upsell-reject-url="https://egk-7d2294.lovable.app/domingo-pronto/acesso" > Quero os 8 planos por R$ 29,90 </cakto-upsell-accept> <cakto-upsell-reject upsell-reject-url="https://egk-7d2294.lovable.app/domingo-pronto/acesso" > Não, obrigado. Ir para o meu Domingo Pronto </cakto-upsell-reject> </cakto-upsell-buttons>
<script src="https://caktoscripts.nyc3.cdn.digitaloceanspaces.com/upsell.js"></script>
<p class="sm" style="margin-top:12px">Você recebe o link no e-mail. 7 dias de garantia.</p></div>
<p class="sm">Plano de organização de refeições. Não substitui orientação de nutricionista ou médico.</p>'''), encoding="utf-8", newline="\n")
