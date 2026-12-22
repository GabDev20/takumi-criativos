"""Monta os PDFs A4 (HTML + Chromium). A paginação é feita no navegador e conferida: nenhuma página pode estourar."""
import base64, html, json, sys, unicodedata
from planos import *
from playwright.sync_api import sync_playwright
def _f(n): return base64.b64encode((SRC / "fonts" / n).read_bytes()).decode()
FONTES = "".join(f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{_f(f'{fam}-{a}-{sub}.woff2')}) format('woff2');unicode-range:{ur}}}"
    for fam, a, w in (("Poppins","800","800"),("Poppins","600","600"),("Inter","400-800","400 800"))
    for sub, ur in (("latin","U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215"),("latin-ext","U+0100-02BA,U+2070-209F,U+2150-215F")))
CSS = FONTES + """
@page{size:210mm 297mm;margin:0}*{margin:0;padding:0;box-sizing:border-box}
:root{--cr:#FFF8EE;--ti:#1E2A2F;--to:#E8613C;--ge:#DCEFF5;--sa:#5E8B6A;--li:#E9DFD0;--mu:#5D676B}
body{font:12.5pt/1.42 Inter,sans-serif;color:var(--ti);-webkit-print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:17mm 16mm 19mm;position:relative;overflow:hidden;break-after:page;background:#fff}
.page.cr{background:var(--cr)}
.pe{position:absolute;left:16mm;right:16mm;bottom:8mm;display:flex;justify-content:space-between;font-size:9.5pt;color:var(--mu)}.pe a{color:var(--to);font-weight:700;text-decoration:none}
h1,h2,h3{font-family:Poppins;font-weight:800;line-height:1.12;letter-spacing:-.01em}
h1{font-size:27pt}h2{font-size:21pt;margin-bottom:3mm}h3{font-size:14pt;margin:5mm 0 2mm}
.k{font:700 10.5pt Inter;color:var(--to);letter-spacing:.05em;text-transform:uppercase;margin-bottom:1.5mm}
p{margin-bottom:2.5mm}.sm{font-size:10.5pt;color:var(--mu)}a{color:inherit}
.box{background:var(--cr);border-radius:4mm;padding:4.5mm 5mm;margin:3mm 0}.gelo{background:var(--ge)}
.selo{display:inline-block;border-radius:99px;background:var(--sa);color:#fff;font:700 10pt Inter;padding:1mm 3mm;margin-right:1.5mm}
.meta{display:flex;gap:2.5mm;flex-wrap:wrap;margin:2.5mm 0 3.5mm}.meta div{background:var(--cr);border-radius:3mm;padding:1.8mm 3.5mm;font-size:10.5pt}.meta b{display:block;font:800 12.5pt Poppins}
.rec{display:grid;grid-template-columns:64mm 1fr;gap:6mm}.rec ul{list-style:none}.rec li{padding:1.25mm 0;border-bottom:.3mm solid var(--li);font-size:11.5pt;line-height:1.3}
ol.m{list-style:none;counter-reset:n}ol.m li{counter-increment:n;position:relative;padding:0 0 2.6mm 9mm;font-size:12pt;border:0;line-height:1.38}ol.m li:before{content:counter(n);position:absolute;left:0;top:.3mm;width:6mm;height:6mm;border-radius:99px;background:var(--to);color:#fff;font:800 10pt/6mm Poppins;text-align:center}
.rq{display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm}.rq div{background:var(--ge);border-radius:3mm;padding:2.8mm 3mm;font-size:10.5pt;line-height:1.32}.rq b{display:block;font:800 11pt Poppins;margin-bottom:.6mm}
.lg ol.m li{font-size:11pt;padding-bottom:1.6mm;line-height:1.3}.lg .rec li{padding-top:.9mm}.lg h3{margin:3.5mm 0 1.5mm}.lg .rq div{font-size:10pt}
.air{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm;margin-bottom:2.5mm}.air div{background:var(--ti);color:#fff;border-radius:3mm;padding:2.6mm 4mm;font-size:10.5pt}.air b{display:block;font:800 19pt/1.15 Poppins}
.nut{font-size:10.5pt;color:var(--mu);margin-top:3mm}
table{width:100%;border-collapse:collapse}td,th{text-align:left;vertical-align:top;padding:1.7mm 2mm;border-bottom:.3mm solid var(--li);font-size:11.5pt;line-height:1.3}th{font:700 10pt Inter;color:var(--mu)}
.dia{white-space:nowrap;font:800 12pt Poppins}.dia small{display:block;font:500 9.5pt Inter;color:var(--mu)}
.gt{position:relative;margin:3mm 0 2mm}.gt .lane{position:relative;border-top:.3mm solid var(--li);margin-left:21mm}.gt .lb{position:absolute;left:-21mm;top:1.4mm;font:700 10pt Inter;width:20mm}
.gt .b{position:absolute;height:8mm;border-radius:1.6mm;font:800 10pt/8mm Poppins;color:#fff;text-align:center;overflow:hidden}.gt .b.p{opacity:.92;background-image:repeating-linear-gradient(135deg,rgba(255,255,255,.28) 0 1mm,transparent 1mm 2.2mm)}
.gt .ax{position:relative;height:6mm;margin-left:21mm;font-size:9pt;color:var(--mu)}.gt .ax span{position:absolute;transform:translateX(-50%)}
.leg{display:grid;grid-template-columns:1fr 1fr;gap:1.2mm 5mm;font-size:11pt}.leg i{display:inline-block;width:6mm;height:6mm;border-radius:1.4mm;color:#fff;font:800 10pt/6mm Poppins;text-align:center;margin-right:2mm}
.st{display:grid;grid-template-columns:16mm 27mm 1fr;gap:3mm;padding:2.1mm 0;border-bottom:.3mm solid var(--li);font-size:11.5pt;line-height:1.33}.st .t{font:800 13pt Poppins}.st .t small{display:block;font:500 9pt Inter;color:var(--mu)}
.tr{display:inline-block;font:700 9.5pt Inter;border-radius:99px;padding:.8mm 2.6mm;color:#fff;background:var(--ti)}.tr.F{background:#C4472A}.tr.S{background:#A36A14}.tr.A{background:#2F7488}.tr.G{background:var(--sa)}.st.p{background:#FBFAF7}.st em{font-style:normal;color:var(--mu);font-size:10.5pt}
.ck{display:inline-block;width:4mm;height:4mm;border:.4mm solid var(--ti);border-radius:1mm;margin-right:2mm;vertical-align:-.6mm}
td{overflow-wrap:break-word}
.cor{font:800 12.5pt Poppins;color:var(--to);padding-top:3.2mm;border:0}
.gav{border:.6mm solid #A9CFDB;background:var(--ge);border-radius:4mm;padding:3mm 4mm;margin-bottom:3mm}.gav h4{font:800 12pt Poppins;margin-bottom:2mm}.pots{display:flex;flex-wrap:wrap;gap:2mm}.pot{background:#fff;border-radius:2mm;border-top:1.6mm solid var(--to);padding:1.6mm 2.6mm;font-size:10pt;line-height:1.25;width:41mm}.pot b{display:block;font:800 10pt Poppins}.pot.s{border-top-color:var(--sa)}
.toc a{display:flex;gap:2mm;text-decoration:none;padding:.75mm 0;font-size:11pt;border-bottom:.2mm dotted #cbbfae;line-height:1.3}.toc a span:last-child{margin-left:auto;font-weight:700;padding-left:3mm}.toc .g{font:800 13pt Poppins;color:var(--to);margin:2.6mm 0 .6mm;break-after:avoid}
.capa{background:var(--cr);padding:0}.op{display:flex;flex-direction:column;justify-content:center}
.passos{counter-reset:p}.passos div{counter-increment:p;background:#fff;border-radius:5mm;padding:6mm 6mm 6mm 24mm;margin-bottom:5mm;position:relative;font-size:13pt}.passos div:before{content:counter(p);position:absolute;left:6mm;top:6mm;width:12mm;height:12mm;border-radius:4mm;background:var(--to);color:#fff;font:800 18pt/12mm Poppins;text-align:center}.passos b{font:800 14.5pt Poppins;display:block}
"""
COR = ["#E8613C", "#5E8B6A", "#2F7488", "#A36A14", "#7A4E8A", "#B03A5B", "#4A5A9A"]
TR = {"B": "Bancada", "S": "Fogão", "F": "Forno", "A": "Airfryer", "G": "Freezer"}
hm = lambda m: f"{m//60}h{m%60:02d}"
esc = html.escape
def link(id): return f'<a href="#r-{id}">{esc(REC[id].nome)}</a>' if id in USADAS else esc(REC[id].nome)
USADAS = set()
def page(c, cls="", id="", flow=False, toc=None, out=None):
    """toc=(nível, título) entra no índice; flow: os filhos de .flow passam para a próxima página se não couberem"""
    t = f' data-toc="{toc[0]}|{esc(toc[1])}"' if toc else ""
    return f'<section class="page {cls}" id="{id}"{t}>{c}<div class="pe"><span>Domingo Pronto</span><a href="#indice">Voltar ao índice</a><span class="n"></span></div></section>'
def como(rc):
    """Bloco final da receita: reaquecer (padrão), lancheira ou do congelado à airfryer."""
    cx = lambda *q: '<div class="rq">' + "".join(f"<div><b>{a}</b>{esc(b)}</div>" for a, b in q) + "</div>"
    if getattr(rc, "air", None):
        t, m, v, f = rc.air
        return f'<h3>Do congelado à airfryer <span class="sm" style="font:500 10pt Inter">(direto do freezer, cesto preaquecido por 3 min, em uma camada só)</span></h3><div class="air"><div><b>{t} °C</b>temperatura</div><div><b>{m} min</b>tempo</div></div>' + cx(("Durante", v), ("Está pronto quando", "Dourado por fora e bem quente no meio." + (" Sem partes rosadas por dentro." if "c" in rc.fl else "")), ("Sem airfryer", f + ", direto do congelado."))
    if getattr(rc, "lanch", None): return '<h3>Do freezer para a lancheira</h3>' + cx(("Para levar", rc.lanch), ("Airfryer", rc.af), ("Micro-ondas", rc.mi))
    return '<h3>Como reaquecer <span class="sm" style="font:500 10pt Inter">(1 porção, até ficar quente por inteiro)</span></h3>' + cx(("Micro-ondas", rc.mi), ("Airfryer", rc.af), ("Fogão", rc.fg))
def pg_receita(rc, marca=None):
    selos = ('<span class="selo">sem glúten</span>' if rc.sg else "") + ('<span class="selo">sem lactose</span>' if rc.sl else "") + ('<span class="selo">sem carne</span>' if rc.veg else "")
    kc, p, c, g = rc.nut
    ex = f'<div class="box" style="padding:3mm 4mm;font-size:11pt"><b>Na véspera:</b> {esc(rc.extra)}</div>' if rc.extra else ""
    dica = f'<p class="sm" style="margin:2.5mm 0 0"><b>Dica:</b> {esc(rc.dica)}</p>' if rc.dica else ""
    return page(f"""<div class="k">{esc(marca or CATS[rc.cat])}</div><h2 style="margin-bottom:2mm">{esc(rc.nome)}</h2><div>{selos}</div>
    <div class="meta"><div>Rende<b>{rc.rende} {rc.un}</b></div><div>Mão na massa<b>{rc.ativo} min</b></div><div>Tempo total<b>{hm(rc.total) if rc.total>=60 else str(rc.total)+' min'}</b></div><div>No freezer<b>{esc(rc.val)}</b></div></div>{ex}
    <div class="rec"><div><h3 style="margin-top:0">Ingredientes</h3><ul>{''.join(f'<li>{esc(x.txt())}</li>' for x in rc.ing if not (x.k=='agua' and x.nota!='morna' and x.nota!='quente' and x.g>=1200))}</ul></div>
    <div><h3 style="margin-top:0">Modo de preparo</h3><ol class="m">{''.join(f'<li>{esc(t)}</li>' for *_, t in rc.modo)}</ol></div></div>
    <h3>Como congelar</h3><p>{esc(rc.cong)} Validade no freezer a -18 °C: <b>{esc(rc.val)}</b>.</p>
    {como(rc)}
    <p class="nut">Valor nutricional aproximado por {'unidade' if rc.un=='unidades' else 'fatia' if rc.un=='fatias' else 'porção'} (base TACO): <b>{round(kc/5)*5} kcal</b> · proteína {p:.0f} g · carboidrato {c:.0f} g · gordura {g:.0f} g</p>{dica}""", id=f"r-{rc.id}", toc=(2, rc.nome), cls="lg" if len(rc.modo) > 7 or sum(len(t) for *_, t in rc.modo) > 760 else "")
def gantt(ag, itens):
    D = ag["dur"]; W = 157; x = lambda m: f"{m*W/D:.2f}mm"; num = {rc.id: k for k, (rc, _) in enumerate(itens)}
    def lane(tr, nome):
        bl = [b for b in ag["blocos"] if b[2] == tr and (b[3] or tr != "B")]; rows = []; h = ""
        for b in sorted(bl, key=lambda b: b[0]):
            for k, e in enumerate(rows):
                if e <= b[0]: rows[k] = b[1]; break
            else: k = len(rows); rows.append(b[1])
            n = num[b[5].id] if b[5] else None
            h += f'<div class="b{"" if b[3] else " p"}" style="left:{x(b[0])};width:calc({x(b[1]-b[0])} - .4mm);top:{1+k*9}mm;background-color:{COR[n] if n is not None else "#8A9296"}">{n+1 if n is not None else ""}</div>'
        return f'<div class="lane" style="height:{max(1,len(rows))*9+1.5}mm"><span class="lb">{nome}</span>{h or "<span class=sm style=line-height:9mm>sem uso neste domingo</span>"}</div>'
    tem = any(b[2] == "A" for b in ag["blocos"])
    ax = "".join(f'<span style="left:{x(m)}">{hm(m)}</span>' for m in range(0, D + 1, 20))
    leg = "".join(f'<div><i style="background:{COR[k]}">{k+1}</i>{link(rc.id)}{" (em dobro)" if m==2 else ""}</div>' for k, (rc, m) in enumerate(itens))
    return f'<div class="gt">{lane("F","Forno")}{lane("S","Fogão")}{lane("A","Airfryer") if tem else ""}{lane("B","Bancada")}<div class="ax">{ax}</div></div><div class="leg">{leg}<div><i style="background:#8A9296"></i>Preparar, lavar e guardar</div></div>'
def passos(ag, itens):
    num = {rc.id: k for k, (rc, _) in enumerate(itens)}; m2 = {rc.id: m for rc, m in itens}; fim = {}
    for b in ag["blocos"]:
        if b[5]: fim[b[5].id] = max(fim.get(b[5].id, 0), b[1])
    linhas = [(b[0], 1 if b[3] else 0, b) for b in ag["blocos"]]
    for k, f in fim.items():
        if ag["dur"] - f > 45: linhas.append((f + 30, 2, (f + 30, f + 30, "G", None, f"{REC[k].nome}: parou de soltar vapor? Tampe, etiquete e leve ao freezer.", REC[k])))
    linhas.sort(key=lambda z: (z[0], z[1])); h = ""
    for _, _, (a, b, tr, at, tx, rc) in linhas:
        n = f'<b style="color:{COR[num[rc.id]]}">{num[rc.id]+1}. {esc(rc.nome)}{" (em dobro)" if m2[rc.id]==2 else ""}</b><br>' if rc and tr != "G" else ""
        if tr == "G": du, ex = "lembrete", ""
        elif at: du, ex = f"{b-a} min", ""
        else: du, ex = f"{b-a} min", f' <em>Anda sozinho: ponha o alarme para {hm(b)}.</em>'
        h += f'<div class="st{"" if at else " p"}"><div class="t">{hm(a)}<small>{du}</small></div><div><span class="tr {tr}">{TR[tr]}</span></div><div>{n}{esc(tx)}{ex}</div></div>'
    return h
DS = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
def lado(p, a):
    ls = [x.strip() for x in p.comb.get(a, "").split("+") if x.strip()]
    return [link(x) if x in REC else x for x in ls]
def pgs_plano(p, k):
    o = []; ref = p.refeicao
    vesp = [f"<b>Sábado antes do domingo {w+1}:</b> " + " ".join(sorted({rc.extra for rc, _ in p.itens[w] if rc.extra})) for w in (0, 1) if any(rc.extra for rc, _ in p.itens[w])]
    un = "marmitas" if p.id == "marmita" else "porções"
    o.append(page(f"""<div class="k">Plano {k}</div><h1 style="font-size:34pt">{esc(p.nome)}</h1><p style="font-size:14pt;margin:3mm 0 6mm">{esc(p.sub[0].upper()+p.sub[1:])}</p>
      <div class="meta" style="gap:4mm">{''.join(f'<div style="background:#fff;padding:4mm 6mm;font-size:12pt">{a}<b style="font-size:19pt">{b}</b></div>' for a,b in (("Por domingo",f"{p.porcoes} {un}"),("Tempo",f"cerca de {p.horas} h"),("Domingos","2")))}</div>
      <div class="box" style="background:#fff;margin-top:6mm">{esc(p.obs)}</div>
      <h3>O que você cozinha</h3>{''.join(f'<p><b>Domingo {w+1}</b> ({hm(p.ag[w]["dur"])} do primeiro corte ao último pote, sendo {hm(p.ag[w]["ativo"])} de mão na massa): ' + ', '.join(link(rc.id)+(' em dobro' if m==2 else '') for rc,m in p.itens[w]) + '.</p>' for w in (0,1))}
      {'<h3>Antes de começar</h3>'+''.join(f'<p>{v}</p>' for v in vesp) if vesp else ''}
      <h3>Neste plano</h3><p>Cardápio dos 14 dias, cronograma dos 2 domingos, lista de compras por corredor e mapa do freezer.</p>
      <p class="sm">Tempos calculados para uma pessoa cozinhando, com 1 forno, 4 bocas e 1 panela de pressão. Na primeira vez, reserve 20 minutos a mais.</p>""", "cr op", f"p-{p.id}", toc=(1, f"Plano {k}: {p.nome}")))
    # cardápio
    rows = ""
    for w in (0, 1):
        for d in range(7):
            n = w * 7 + d + 1
            if d in p.quando:
                it = p.menu[w][p.quando.index(d)]
                if len(it) == 2: c = f"<b>{link(it[0])}</b><br><b>{link(it[1])}</b> <span class=sm>(uma para cada pessoa; amanhã, troquem)</span>"
                else:
                    l = lado(p, it[0]); c = f"<b>{link(it[0])}</b>" + (f"<br><span class=sm>com {' e '.join(l)}</span>" if l else "")
            else: c = f"<span class=sm>{esc(p.livre)}</span>"
            rows += f'<tr><td class="dia">Dia {n}<small>{DS[d]}</small></td><td>{c}</td></tr>'
        if w == 0: rows += '<tr><td colspan=2 style="background:var(--ge);font-weight:700">Dia 7 é o segundo domingo de cozinha.</td></tr>'
    o.append(page(f'<div class="k">{esc(p.nome)}</div><h2>Cardápio dos 14 dias</h2><p class="sm">Refeição planejada: {ref.lower()}. Na noite anterior, passe o pote do dia do freezer para a geladeira, ou aqueça direto do congelado.</p><table class="flow">{rows}</table>', id=f"c-{p.id}", toc=(2, "Cardápio dos 14 dias")))
    for w in (0, 1):
        a = p.ag[w]
        o.append(page(f'<div class="k">{esc(p.nome)} · domingo {w+1}</div><h2>Cronograma minuto a minuto</h2><p>{p.porcoes} {un} em <b>{hm(a["dur"])}</b>, com {hm(a["ativo"])} de mão na massa. Bloco cheio: você trabalha. Bloco listrado: anda sozinho.</p>{gantt(a,p.itens[w])}<div class="box gelo" style="font-size:11pt;padding:3mm 4mm">Quando o alarme tocar, desligue ou tire do forno na hora, mesmo no meio de outra tarefa. Porcione em potes rasos: nada fica fora da geladeira por mais de 2 horas.</div><div class="flow">{passos(a,p.itens[w])}</div>', id=f"d{w+1}-{p.id}", toc=(2, f"Cronograma do domingo {w+1}")))
    # compras
    T = [compra(p.itens[w]) for w in (0, 1)]; body = ""
    sal = [sum("salada" in p.comb.get(x, "") for it in p.menu[w] for x in it) for w in (0, 1)]; ov = [sum("ovo mexido" in p.comb.get(x, "") for it in p.menu[w] for x in it) * 2 * p.pessoas for w in (0, 1)]
    for c, nome in enumerate(CORR):
        ks = sorted({k for t in T for k in t if ING[k]["corr"] == c}, key=lambda k: (ING[k]["compra"] == "gosto", unicodedata.normalize("NFD", ING[k]["nome"])))
        l = ""
        for x in ks:
            v = [fmtc(x, t[x] + (ov[w] * 50 if x == "ovo" else 0)) if x in t else (f"{ov[w]} un." if x == "ovo" and ov[w] else "–") for w, t in enumerate(T)]
            nm = ING[x]["pl"].split(" (tipo")[0] if ING[x]["compra"] == "un" else ING[x]["nome"].split("|")[0]
            if ING[x]["compra"] == "gosto": v = ["a gosto" if x in t else "–" for t in T]
            l += f'<tr><td><span class="ck"></span>{esc(nm[0].upper()+nm[1:])}</td><td>{v[0]}</td><td>{v[1]}</td></tr>'
        if c == L and "ovo" not in ks and sum(ov): l += f'<tr><td><span class="ck"></span>Ovos (para o ovo mexido)</td><td>{str(ov[0])+" un." if ov[0] else "–"}</td><td>{str(ov[1])+" un." if ov[1] else "–"}</td></tr>'
        if c == H and sum(sal): l += f'<tr><td><span class="ck"></span>Folhas e legumes para a salada fresca (compre na semana)</td>{''.join('<td>'+(f'{z} saladas' if z else '–')+'</td>' for z in sal)}</tr>'
        if l: body += f'<tr><td class="cor" colspan=3>{nome}</td></tr>{l}'
    o.append(page(f'<div class="k">{esc(p.nome)}</div><h2>Lista de compras por corredor</h2><p class="sm">Uma coluna para cada domingo. Os secos você pode comprar de uma vez; carnes e verduras, compre perto de cada domingo. Pesos já arredondados para cima.</p><table class="flow"><tr><th style="width:92mm">Item</th><th>Domingo 1</th><th>Domingo 2</th></tr>{body}</table>', id=f"l-{p.id}", toc=(2, "Lista de compras por corredor")))
    # mapa do freezer
    for w in (0, 1):
        dias = [(w * 7 + p.quando[d] + 1, x) for d, it in enumerate(p.menu[w]) for x in it]
        nd = p.quando[-1] + 1; c1 = w * 7 + max(2, p.quando[0]); c2 = c1 + (nd - (c1 - w * 7) + 1) // 2
        pq = "2 potes" if p.pessoas == 2 and p.id != "marmita" else f"{p.pessoas} porções" if p.pessoas > 2 else "1 pote"
        pt = lambda n, x: f'<div class="pot"{" style=width:52mm" if p.id == "marmita" else ""}><b>Dia {n}</b>{esc(REC[x].nome)}<br><span class="sm" style="font-size:9pt">{pq}</span></div>'
        g = lambda t, q: f'<div class="gav"><h4>{t}</h4><div class="pots">{"".join(q) or "<span class=sm>vazia</span>"}</div></div>'
        ac = []
        for rc, m in p.itens[w]:
            if rc.cat == "acomp" or rc.id not in dict(p.dom[w][0]):
                u = p.uso[w].get(rc.id, 0); t = rc.rende * m
                ac.append(f'<div class="pot s"><b>{esc(rc.nome)}</b>{t} porções{f"<br><span class=sm style=font-size:9pt>{t-u} de reserva</span>" if t>u else ""}</div>')
        o.append(page(f'''<div class="k">{esc(p.nome)} · domingo {w+1}</div><h2>Mapa do freezer</h2><p class="sm">Ordem de consumo: de cima para baixo, do dia menor para o maior. Peixe sempre primeiro.</p>
        {g("Geladeira (comer nos 2 primeiros dias, sem congelar)",[pt(n,x) for n,x in dias if n<=c1]) if p.quando[0]<2 else ""}{g("Gaveta de cima",[pt(n,x) for n,x in dias if c1<n<=c2])}{g("Gaveta do meio",[pt(n,x) for n,x in dias if n>c2])}{g("Gaveta de baixo: acompanhamentos e reserva",ac) if ac else ""}
        <div class="box"><b>Só tem o congelador da geladeira?</b> Use sacos próprios para alimentos no lugar dos potes: encha, tire o ar, achate até 2 cm e congele deitados em uma assadeira. Depois de firmes, guarde em pé, como livros: à esquerda os dias {c1+1} a {c2}, no meio {f'os dias {c2+1} a {w*7+nd}' if w*7+nd>c2+1 else f'o dia {c2+1}'} {'e à direita os acompanhamentos' if ac else 'e deixe a direita livre para o gelo'}. Consuma em até 1 mês.</div>''', id=f"m{w+1}-{p.id}", toc=(2, f"Mapa do freezer, domingo {w+1}")))
    return o
GUIA = [("Esfrie rápido.","Comida pronta não deve ficar fora da geladeira por mais de 2 horas (1 hora em dia muito quente). Divida em potes rasos para esfriar mais depressa."),
("Congele logo.","Se a comida foi para a geladeira, congele em até 3 a 4 dias."),
("Freezer a -18 °C ou menos.","Em congelador de geladeira de uma porta, que costuma ser menos frio, consuma em até 1 mês e siga o manual da sua geladeira."),
("Etiquete tudo:","nome, data de preparo e “consumir até”."),
("Prazos de melhor qualidade:","pratos prontos, sopas e ensopados, 2 a 3 meses; carne cozida, 2 a 3 meses; frango cozido, até 4 meses; peixe, prefira em até 1 mês. O congelamento mantém a comida segura; o prazo é de sabor e textura."),
("Descongele do jeito certo:","na geladeira de um dia para o outro, no micro-ondas (e aqueça na hora) ou aqueça direto do congelado, que leva cerca de 1,5 vez o tempo. Nunca descongele na pia, em temperatura ambiente."),
("Reaqueça bem:","até ficar quente por inteiro, soltando vapor (74 °C se você tiver termômetro)."),
("Recongelar:","o que foi descongelado na geladeira e não foi aquecido pode voltar ao freezer, com alguma perda de textura. O que ficou fora da geladeira por mais de 2 horas, não.")]
def pg_guia():
    return page('<div class="k">Leia antes do primeiro domingo</div><h2>Guia do Congelamento Seguro</h2><div class="flow">' + "".join(f'<div class="st" style="grid-template-columns:11mm 1fr;font-size:13pt;padding:3.2mm 0"><div class="t" style="color:var(--to)">{k}</div><div><b>{a}</b> {b}</div></div>' for k, (a, b) in enumerate(GUIA, 1)) + '</div><p class="sm" style="margin-top:4mm">Base: USDA FSIS, “Freezing and Food Safety” e “Leftovers and Food Safety”.</p>', id="guia", toc=(1, "Guia do Congelamento Seguro"))
FREEZER = """<svg viewBox="0 0 420 330" style="width:128mm"><rect x="60" y="8" width="300" height="314" rx="22" fill="#fff" stroke="#1E2A2F" stroke-width="6"/>%s</svg>""" % "".join(
    f'<rect x="80" y="{28+k*96}" width="260" height="86" rx="10" fill="#DCEFF5"/>' + "".join(f'<g transform="translate({92+j*62},{48+k*96})"><rect width="54" height="52" rx="7" fill="{c}"/><rect x="-2" y="-8" width="58" height="12" rx="5" fill="#1E2A2F"/><rect x="8" y="16" width="38" height="22" rx="3" fill="#fff"/><rect x="13" y="22" width="28" height="3" fill="#1E2A2F"/><rect x="13" y="29" width="18" height="3" fill="#1E2A2F"/></g>' for j, c in enumerate(cs)) for k, cs in enumerate((("#E8613C","#5E8B6A","#E8613C","#F0A85A"),("#5E8B6A","#F0A85A","#E8613C","#5E8B6A"),("#F0A85A","#E8613C","#5E8B6A","#E8613C"))))
def capa(tit, sub, itens):
    return f'<section class="page capa"><div style="background:var(--to);height:9mm"></div><div style="padding:17mm 18mm 0"><div class="k" style="font-size:13pt">Domingo Pronto</div><h1 style="font-size:43pt">{tit}</h1><p style="font-size:17pt;margin-top:5mm;line-height:1.35">{sub}</p></div><div style="text-align:center;margin-top:9mm">{FREEZER}</div><div style="padding:9mm 18mm 0;display:flex;flex-wrap:wrap;gap:3mm">{"".join(f"<span class=selo style=font-size:12.5pt;padding:2mm+4.5mm>{x}</span>".replace("+"," ").replace("style=font-size:12.5pt;padding:2mm 4.5mm","style=\'font-size:12.5pt;padding:2mm 4.5mm\'") for x in itens)}</div></section>'
def indice(): return '<section class="page cr" id="indice"><h2>Índice</h2><p class="sm">Toque no título para ir direto à página.</p><div class="toc flow"></div><div class="pe"><span>Domingo Pronto</span><span></span><span class="n"></span></div></section>'
NOTA = '<p class="sm">Valores nutricionais: aproximados, calculados com a TACO (Tabela Brasileira de Composição de Alimentos, Unicamp) a partir dos ingredientes crus. Alguns ingredientes que a tabela não traz usam valor médio de rótulo.</p><p class="sm">Selos “sem glúten” e “sem lactose”: consideram os ingredientes da lista. Confira sempre o rótulo dos industrializados (linguiça, extrato, temperos), principalmente em caso de alergia ou doença celíaca.</p><p class="sm">Plano de organização de refeições. Não substitui orientação de nutricionista ou médico.</p>'
JS = r"""()=>{
 const over=p=>{const pe=p.querySelector('.pe').getBoundingClientRect().top-14;let m=0;p.querySelectorAll('*').forEach(e=>{if(e.closest('.pe')||e.tagName=='rect')return;m=Math.max(m,e.getBoundingClientRect().bottom)});return m>pe;};
 const flui=()=>{let i=0;while(true){const ps=[...document.querySelectorAll('.page')];if(i>=ps.length)break;const p=ps[i];i++;const f=p.querySelector('.flow');if(!f||!over(p))continue;
  const n=p.cloneNode(false);n.removeAttribute('data-toc');n.id='';const k=p.querySelector('.k')?.cloneNode(true),h=p.querySelector('h2').cloneNode(true);h.style.fontSize='15pt';h.textContent+=' (continuação)'.replace(/^/,h.textContent.includes('continuação')?'':'');h.textContent=h.textContent.replace(' (continuação) (continuação)',' (continuação)');
  if(k)n.append(k);n.append(h);const g=f.cloneNode(false);n.append(g);const resto=[];const cont=f.tagName=='TABLE'?f.tBodies[0]:f;const alvo=f.tagName=='TABLE'?g.appendChild(document.createElement('tbody')):g;
  while(over(p)&&cont.children.length>1){const l=cont.lastElementChild;l.remove();alvo.prepend(l);}
  while(cont.children.length>1&&(cont.lastElementChild.querySelector('.cor')||cont.lastElementChild.classList.contains('g'))){const l=cont.lastElementChild;l.remove();alvo.prepend(l);}
  let s=f.nextElementSibling;while(s&&!s.classList.contains('pe')){const z=s.nextElementSibling;n.append(s);s=z;}
  n.append(p.querySelector('.pe').cloneNode(true));p.after(n);}};
 const t=document.querySelector('.toc');
 if(t)document.querySelectorAll('[data-toc]').forEach(p=>{const[l,x]=p.dataset.toc.split('|');const a=document.createElement('a');a.href='#'+p.id;a.className=l=='1'?'g':'';a.innerHTML='<span></span><span></span>';a.firstChild.textContent=x;t.append(a);});
 flui();
 const ps=[...document.querySelectorAll('.page')];ps.forEach((p,i)=>{const n=p.querySelector('.n');if(n)n.textContent=i+1;});
 document.querySelectorAll('.toc a').forEach(a=>{const p=document.getElementById(a.getAttribute('href').slice(1));a.lastChild.textContent=ps.indexOf(p)+1;});
 const ruim=[];ps.forEach((p,i)=>{if(!p.querySelector('.pe'))return;if(over(p))ruim.push([i+1,'estoura',p.id]);p.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect(),q=p.getBoundingClientRect();if(r.right>q.right-20&&r.width>0)ruim.push([i+1,'lateral',e.className]);if(!e.closest('.gt')&&!e.closest('svg')&&getComputedStyle(e).overflow=='hidden'&&e.scrollHeight>e.clientHeight+2)ruim.push([i+1,'cortado',e.textContent.slice(0,30)])})});
 return {n:ps.length,ruim:ruim.slice(0,20),mapa:Object.fromEntries(ps.map((p,i)=>[p.id||('x'+i),i+1]))};}"""
def gera(paginas, saida, titulo):
    saida.parent.mkdir(parents=True, exist_ok=True)
    doc = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{titulo}</title><style>{CSS}</style></head><body>{"".join(paginas)}</body></html>'
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 794, "height": 1123}); pg.set_content(doc); pg.evaluate("document.fonts.ready")
        info = pg.evaluate(JS); pg.pdf(path=str(saida), prefer_css_page_size=True, print_background=True, outline=False, tagged=True); b.close()
    # marcadores do PDF (menu lateral)
    import pymupdf
    d = pymupdf.open(saida); toc = []
    import re as _r
    for l, t, i in _r.findall(r'id="([^"]*)" data-toc="(\d)\|([^"]*)"', doc): toc.append([int(t), html.unescape(i), info["mapa"][l]])
    if toc: d.set_toc(toc); d.set_metadata({"title": titulo, "author": "Domingo Pronto"}); d.save(str(saida) + ".tmp", garbage=3, deflate=True); d.close(); pathlib.Path(str(saida) + ".tmp").replace(saida)
    print(saida.name, info["n"], "páginas", "PROBLEMAS" if info["ruim"] else "sem estouro", info["ruim"]); return info
