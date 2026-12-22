"""Domingo Pronto: ingredientes, receitas (DSL), nutrição (TACO), selos, agenda do domingo e lista de compras.

Tudo sai da mesma base: a receita diz os passos com trilha e minutos, e daí vêm o tempo da receita,
o cronograma do domingo e a lista de compras. Assim os números sempre batem.
Passo: letra + minutos + texto. B bancada, S fogão, F forno, A airfryer.
MAIÚSCULA = a pessoa trabalha; minúscula = o passo anda sozinho."""
import json, math, pathlib, re, itertools, random
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent / "out"
TACO = {int(k): v for k, v in json.load(open(SRC / "dados/taco.json", encoding="utf-8")).items()}
CORR = ["Hortifrúti", "Açougue", "Mercearia", "Laticínios e ovos", "Congelados"]
H, A, M, L, C = range(5)
# chave: (nome singular|plural, id TACO ou [kcal,prot,carb,gord] por 100 g, corredor, {unidade: gramas}, marcas) g=glúten l=lactose c=carne/peixe o=ovo
ING = {}
def i(k, nome, taco, corr, un=None, fl="", compra="g"):
    ING[k] = dict(k=k, nome=nome.split("|")[0], pl=nome.split("|")[-1], n=TACO[taco][1:] if isinstance(taco, int) else taco, corr=corr, un=un or {}, fl=fl, compra=compra)
Z = [0, 0, 0, 0]
# hortifrúti
i("cebola", "cebola|cebolas", 107, H, {"un": 120}, compra="un"); i("alho", "alho|alho", 82, H, {"dente": 4}, compra="alho")
i("tomate", "tomate|tomates", 157, H, {"un": 110}, compra="un"); i("cenoura", "cenoura|cenouras", 110, H, {"un": 110}, compra="un")
i("batata", "batata|batatas", 92, H, {"un": 150}, compra="un"); i("bdoce", "batata-doce|batatas-doces", 89, H, {"un": 250}, compra="un")
i("mandioquinha", "mandioquinha", 87, H); i("mandioca", "mandioca descascada", 130, H); i("abobora", "abóbora cabotiá", 65, H)
i("abobrinha", "abobrinha|abobrinhas", 71, H, {"un": 250}, compra="un"); i("berinjela", "berinjela|berinjelas", 96, H, {"un": 300}, compra="un")
i("pimentao", "pimentão|pimentões", 145, H, {"un": 160}, compra="un"); i("chuchu", "chuchu|chuchus", 113, H, {"un": 250}, compra="un")
i("brocolis", "brócolis", 101, H); i("couveflor", "couve-flor", 117, H); i("couve", "couve-manteiga", 115, H, {"folha": 25})
i("vagem", "vagem", 162, H); i("repolho", "repolho", 149, H); i("espinafre", "espinafre", 119, H); i("alhoporo", "alho-poró", 83, H, {"un": 120}, compra="un")
i("salsinha", "salsinha", 153, H, {"cs": 4, "maço": 60}, compra="maco"); i("cebolinha", "cebolinha", 108, H, {"cs": 4}, compra="maco"); i("coentro", "coentro ou salsinha", 153, H, {"cs": 4}, compra="maco")
i("manjericao", "manjericão", 133, H, {"cs": 3}, compra="maco"); i("gengibre", "gengibre ralado", [80, 1.8, 18, .8], H, {"cc": 3, "cs": 8})
i("limao", "limão|limões", 220, H, {"un": 80}, compra="un"); i("laranja", "laranja|laranjas", 214, H, {"un": 180}, compra="un")
i("banana", "banana madura|bananas maduras", 182, H, {"un": 80}, compra="un"); i("bterra", "banana-da-terra madura|bananas-da-terra maduras", 175, H, {"un": 180}, compra="un")
i("maca", "maçã|maçãs", 222, H, {"un": 140}, compra="un"); i("morango", "morango", 239, H); i("manga", "manga|mangas", 229, H, {"un": 300}, compra="un"); i("mamao", "mamão", 225, H)
i("beterraba", "beterraba|beterrabas", 98, H, {"un": 150}, compra="un"); i("inhame", "inhame", 126, H)
# açougue
i("peito", "peito de frango sem osso e sem pele", 409, A, fl="c"); i("sobrecoxa", "sobrecoxa de frango sem osso e sem pele", 414, A, fl="c")
i("frangomoido", "peito de frango moído", 409, A, fl="c"); i("patinho", "patinho moído", 376, A, fl="c"); i("acem", "acém em cubos", 329, A, fl="c")
i("musculo", "músculo em cubos", 372, A, fl="c"); i("alcatra", "alcatra em tiras", 369, A, fl="c"); i("lombo", "lombo de porco", 433, A, fl="c")
i("pernil", "pernil de porco sem osso", 436, A, fl="c"); i("peixe", "filé de merluza ou tilápia", 302, A, fl="c"); i("linguica", "linguiça de frango", 418, A, fl="c")
# mercearia
XC = lambda g: {"xic": g, "cs": g / 16, "cc": g / 48}
i("arroz", "arroz branco", 4, M, XC(190), compra="pct1000"); i("arrozint", "arroz integral", 2, M, XC(190), compra="pct1000")
i("feijao", "feijão-carioca", 562, M, XC(190), compra="pct1000"); i("feijaopreto", "feijão-preto", 568, M, XC(190), compra="pct1000"); i("fradinho", "feijão-fradinho", 564, M, XC(180), compra="pct500")
i("lentilha", "lentilha", 578, M, XC(190), compra="pct500"); i("graobico", "grão-de-bico", 575, M, XC(180), compra="pct500"); i("ervilhaseca", "ervilha seca partida", [341, 22, 60, 1.2], M, XC(200), compra="pct500")
i("macarrao", "macarrão parafuso", 40, M, fl="g", compra="pct500"); i("trigo", "farinha de trigo", 35, M, XC(120), "g", "pct1000"); i("trigoint", "farinha de trigo integral", [339, 13, 70, 2.2], M, XC(120), "g", "pct1000")
i("quibe", "trigo para quibe", 35, M, XC(170), "g", "pct500"); i("rosca", "farinha de rosca", 34, M, XC(110), "g", "pct500"); i("aveia", "aveia em flocos", 7, M, XC(90), "g", "pct500")
i("fuba", "fubá", 43, M, XC(125), compra="pct500"); i("mandiocaf", "farinha de mandioca", 122, M, XC(140), compra="pct500"); i("tapioca", "goma de tapioca", [240, 0, 60, 0], M, XC(120), compra="pct500")
i("polvilhodoce", "polvilho doce", 146, M, XC(120), compra="pct500"); i("polvilhoazedo", "polvilho azedo", 146, M, XC(120), compra="pct500"); i("amido", "amido de milho", 42, M, XC(120)); i("farroz", "farinha de arroz", 31, M, XC(140), compra="pct500")
i("milharina", "flocão de milho", 33, M, XC(120), compra="pct500")
i("oleo", "óleo", 272, M, {"cs": 12, "cc": 4, "xic": 190}); i("azeite", "azeite", 260, M, {"cs": 12, "cc": 4, "xic": 190})
i("tomatelata", "tomate pelado", 160, M, {"lata": 400}, compra="lata400"); i("passata", "passata de tomate", 160, M, XC(240), compra="pct500"); i("extrato", "extrato de tomate", 158, M, {"cs": 18})
i("lcoco", "leite de coco", 523, M, {"ml": 1, "xic": 200}, compra="vidro200"); i("shoyu", "molho shoyu", 518, M, {"cs": 15}, "g"); i("mostarda", "mostarda", [66, 4, 5, 4], M, {"cs": 15, "cc": 5})
i("mel", "mel", 507, M, {"cs": 21, "cc": 7}); i("vinagre", "vinagre", Z, M, {"cs": 15, "xic": 240}); i("milhol", "milho em conserva", 45, M, {"lata": 170}, compra="lata170")
i("azeitona", "azeitona verde sem caroço", 521, M, {"xic": 120}); i("palmito", "palmito em conserva", 139, M); i("sardinha", "sardinha em conserva escorrida", 319, M, {"lata": 85}, "c", "lata85"); i("atum", "atum em conserva escorrido", 277, M, {"lata": 120}, "c", "lata120")
i("acucar", "açúcar", 494, M, {"xic": 180, "cs": 12}); i("mascavo", "açúcar mascavo", 493, M, {"xic": 150, "cs": 10}); i("cacau", "cacau em pó", [330, 20, 50, 12], M, {"cs": 7, "xic": 90}); i("chocolate", "chocolate meio amargo picado", 498, M, {"xic": 150}, "l")
i("fermento", "fermento químico em pó", 513, M, {"cs": 12, "cc": 4}); i("biologico", "envelope de fermento biológico seco (10 g)|envelopes de fermento biológico seco (10 g)", [325, 40, 41, 7], M, {"cc": 3.3, "un": 10}, compra="un"); i("passas", "uva-passa", [299, 3, 79, .5], M, {"xic": 140})
i("castanha", "castanha-de-caju picada", 588, M, {"xic": 120}); i("amendoim", "pasta de amendoim integral", [590, 25, 20, 48], M, {"cs": 20}); i("coco", "coco ralado sem açúcar", [592, 6, 24, 57], M, {"xic": 80, "cs": 6}); i("chia", "gergelim", 593, M, {"cs": 9})
i("goiabada", "goiabada", 199, M); i("paoforma", "pão de forma integral|fatias de pão de forma integral", 52, M, {"fatia": 25}, "gl", "pct500"); i("paofrances", "pão francês|pães franceses", 53, M, {"un": 50}, "g", "un")
i("tortilha", "tortilha de trigo (tipo rap10)|tortilhas de trigo (tipo rap10)", [300, 8, 50, 7], M, {"un": 35}, "g", "un"); i("massapastel", "massa de pastel em disco|discos de massa de pastel", 59, M, {"un": 20}, "g", "un")
i("sal", "sal", Z, M, {"cc": 5}, compra="gosto"); i("agua", "água", Z, None, {"xic": 240, "l": 1000, "ml": 1, "cs": 15})
for k, n in dict(pimenta="pimenta-do-reino", paprica="páprica doce", cominho="cominho", oregano="orégano", curry="curry em pó", louro="folha de louro|folhas de louro", canela="canela em pó", noz="noz-moscada", acafrao="cúrcuma (açafrão-da-terra)", alecrim="alecrim seco", chimi="chimichurri seco", baunilha="essência de baunilha").items():
    i(k, n, Z, M, {"cc": 2, "un": .2, "cs": 5}, compra="gosto")
i("curry", "curry em pó (confira se não leva trigo)", Z, M, {"cc": 2, "cs": 6}, compra="gosto")
# laticínios e ovos
i("ovo", "ovo|ovos", 489, L, {"un": 50}, "o", "un"); i("leite", "leite integral", [61, 3.2, 4.7, 3.3], L, {"ml": 1, "xic": 240, "cs": 15}, "l"); i("mucarela", "muçarela ralada", 463, L, {"xic": 100, "cs": 8, "fatia": 20}, "l")
i("parmesao", "parmesão ralado", 464, L, {"xic": 90, "cs": 6}, "l"); i("meiacura", "queijo meia cura ralado", 462, L, {"xic": 100}, "l"); i("ricota", "ricota", 469, L, fl="l"); i("iogurte", "iogurte natural", 448, L, {"xic": 240, "ml": 1}, "l", "pote170")
i("manteiga", "manteiga", 262, L, {"cs": 14, "cc": 5}, "l"); i("minas", "queijo minas padrão", 462, L, fl="l"); i("presunto", "presunto magro", 439, L, {"fatia": 15}, "c")
# congelados
i("ervilha", "ervilha congelada", 559, C, {"xic": 130}, compra="pct300"); i("milho", "milho-verde congelado", 44, C, {"xic": 140}, compra="pct300"); i("frutas", "frutas vermelhas congeladas", [45, .8, 11, .3], C, {"xic": 140}, compra="pct300")
i("espinafrec", "espinafre congelado", 119, C, compra="pct300"); i("brocolisc", "brócolis congelado", 101, C, compra="pct300")

def fr(x):
    q = {0.25: "¼", 0.5: "½", 0.75: "¾", 0.33: "⅓", 0.67: "⅔"}
    a = int(x + 1e-6); b = round(x - a, 2)
    return (str(a) if a else "") + (" " if a and b else "") + (q.get(b, str(b).replace("0.", "0,")) if b else "") if b else str(a)
UN = {"xic": ("xícara", "xícaras"), "cs": ("colher (sopa)", "colheres (sopa)"), "cc": ("colher (chá)", "colheres (chá)"), "dente": ("dente", "dentes"), "folha": ("folha", "folhas"), "fatia": ("fatia", "fatias"), "lata": ("lata", "latas"), "maço": ("maço", "maços")}
class Ing:
    def __init__(s, t):
        t, _, s.nota = t.partition(";"); q, u, k = t.split()
        s.k = k; s.u = u; s.q = eval(q, {}) if "/" in q else float(q); d = ING[k]; s.d = d
        s.g = s.q * (1 if u in("g","ml") else 1000 if u in("kg","l") else d["un"][u])
    def txt(s, m=1):
        q = s.q * m; d = s.d; nota = s.nota
        if s.u in ("un", "dente") and q > 1: nota = re.sub(r"^(picad|ralad|amassad|inteir)([ao])\b", r"\1\2s", nota)
        if s.u in ("un", "dente") and q > 1: nota = nota.replace("s e espremida", "s e espremidas")
        nt = f", {nota}" if nota else ""
        if s.u in ("g", "ml"):
            return (f"{q/1000:g}".replace(".", ",") + (" kg" if s.u == "g" else " litro") if q >= 1000 else f"{q:g} {s.u}") + f" de {d['nome']}{nt}"
        if s.u in ("kg", "l"): return f"{q:g}".replace(".", ",") + (" kg" if s.u == "kg" else " litro" if q < 2 else " litros") + f" de {d['nome']}{nt}"
        if s.u == "un": return f"{fr(q)} {d['nome'] if q < 2 else d['pl']}{nt}"
        a, b = UN[s.u]; nome = d['nome']
        return f"{fr(q)} {a if q < 2 else b} de {nome}{nt}"

CATS = {"prot": "Proteínas", "acomp": "Acompanhamentos", "marm": "Marmitas completas", "sopa": "Sopas e caldos", "molho": "Molhos-base", "cafe": "Cafés da manhã e lanches"}
REC = {}
# reaquecimento por tipo: (micro-ondas, airfryer, fogão)
RQ = {
 "prato": ("Do congelado: 5 a 6 min em potência média-alta, mexendo na metade.", "160 °C por 18 a 20 min, em pote próprio para airfryer coberto com papel-alumínio.", "Descongele na geladeira e aqueça em fogo baixo por 6 a 8 min com 2 colheres de água, com tampa."),
 "molhado": ("Do congelado: 5 a 7 min em potência média-alta, mexendo na metade.", "Não é a melhor opção para pratos com caldo; use o micro-ondas ou o fogão.", "Do congelado: fogo baixo por 12 a 15 min, com tampa e 3 colheres de água."),
 "sopa": ("Do congelado: 6 a 8 min em potência alta, mexendo 2 vezes.", "Não indicado para sopas e caldos.", "Do congelado: fogo baixo por 12 a 15 min com ¼ de xícara de água, mexendo até ferver."),
 "graos": ("Do congelado: 3 a 4 min com 1 colher (sopa) de água, tampado.", "Não indicado: resseca.", "Do congelado: fogo baixo por 6 a 8 min com 3 colheres (sopa) de água, com tampa."),
 "pure": ("Do congelado: 4 a 5 min, mexendo na metade para voltar a ficar liso.", "Não indicado sozinho; funciona como cobertura de escondidinho.", "Do congelado: fogo baixo por 8 a 10 min, mexendo, com 2 colheres de água."),
 "assado": ("Do congelado: 2 a 3 min em potência média (fica macio, sem casquinha).", "180 °C por 10 a 12 min, direto do congelado, virando na metade.", "Descongele na geladeira e doure em frigideira tampada, fogo baixo, 4 a 5 min de cada lado."),
 "gratin": ("Do congelado: 6 a 7 min em potência média.", "160 °C por 20 a 25 min coberto e mais 5 min sem cobrir para gratinar.", "Não indicado: prefira micro-ondas, airfryer ou forno (180 °C por 35 min)."),
 "molho": ("Do congelado: 3 a 4 min, mexendo na metade.", "Não indicado para molhos.", "Do congelado: fogo baixo por 6 a 8 min, com tampa, até ferver."),
 "massa": ("Do congelado: 40 s a 1 min por unidade.", "160 °C por 5 a 6 min, direto do congelado.", "Frigideira tampada, fogo baixo, 3 a 4 min de cada lado."),
}
class Rec:
    def __init__(s, id, nome, cat, rende, ing, modo, rq="prato", cong="", val="3 meses", un="porções", mi=None, af=None, fg=None, dica="", peq=0, extra=None):
        s.id, s.nome, s.cat, s.rende, s.un, s.cong, s.val, s.dica = id, nome, cat, rende, un, cong, val, dica
        s.ing = [Ing(x.strip()) for x in ing.split("|")]
        s.modo = []
        for l in [x.strip() for x in modo.strip().split("\n") if x.strip()]:
            m = re.match(r"([BSFAbsfa])(\d+) (.+)", l); assert m, (id, l)
            t = int(m[2])
            if m[1] == "B": t = max(t + 1, round(t * 1.25))  # ritmo de cozinha de casa, sem correria
            s.modo.append((m[1].upper(), t, m[1].isupper(), m[3]))
        s.ativo = sum(t for _, t, at, _ in s.modo if at); s.total = sum(t for _, t, _, _ in s.modo)
        r = RQ[rq]; s.mi, s.af, s.fg = mi or r[0], af or r[1], fg or r[2]
        fl = "".join(x.d["fl"] for x in s.ing); s.fl = fl
        s.sg, s.sl, s.veg = "g" not in fl, "l" not in fl, "c" not in fl
        tot = [sum(x.d["n"][j] * x.g / 100 for x in s.ing) for j in range(4)]; s.nut = [t / rende for t in tot]
        s.peso = sum(x.g for x in s.ing if x.k != "agua") / rende
        s.extra = extra
        assert id not in REC, id
        REC[id] = s
def r(*a, **k): return Rec(*a, **k)

# ------------------------------------------------------------------ agenda do domingo
MAX = {"F": 1, "A": 1, "S": 4, "P": 1}  # P = panela de pressão (uma só)
INICIO = (10, 'Prepare a bancada: lave os legumes, separe as carnes em tigelas, deixe potes, tampas e etiquetas à mão e ferva uma chaleira de água.')
FINAL = (8, 'Arremate: tampe e etiquete os últimos potes, organize o freezer pelo mapa e lave a louça que sobrou.')
LOUCA = (6, 'Louça da metade: lave tábua, facas e tigelas e libere a bancada.')
def agenda(itens, limite, seed=7, tentativas=4000):
    """itens: [(Rec, mult)]. Uma pessoa só (passos ativos nunca se sobrepõem), 1 forno, 1 airfryer, 3 bocas.
    Devolve lista de blocos (ini, fim, trilha, ativo, texto, rec) com o menor tempo encontrado."""
    jobs = []
    for rc, m in itens:
        st = [(tr, round(t * (1.35 if at and m > 1 else 1)), at, tx) for tr, t, at, tx in rc.modo]
        jobs.append((rc, st))
    rnd = random.Random(seed); best = None; n = len(jobs)
    def roda(prio):
        ptr = [0] * n; livre = [INICIO[0]] * n; mao = INICIO[0]; lou = False; uso = {"F": [], "A": [], "S": [], "P": []}; blocos = [(0, INICIO[0], 'B', True, INICIO[1], None)]
        rs = lambda tr, tx: [] if tr == "B" else ["S", "P"] if tr == "S" and "pressão" in tx else [tr]
        def cabe(q, a, b):
            while True:
                m = 0
                for tr in q:
                    conf = [y for x, y in uso[tr] if x < b and y > a]
                    if len(conf) >= MAX[tr]: m = max(m, min(conf))
                if m <= a: return a
                b += m - a; a = m
        while any(ptr[j] < len(jobs[j][1]) for j in range(n)):
            if not lou and mao >= limite * .45:
                blocos.append((mao, mao + LOUCA[0], 'B', True, LOUCA[1], None)); mao += LOUCA[0]; lou = True
            cand = []
            for j in range(n):
                if ptr[j] >= len(jobs[j][1]): continue
                tr, t, at, tx = jobs[j][1][ptr[j]]
                a = max(livre[j], mao if at else 0)
                while True:
                    a2 = cabe(rs(tr, tx), a, a + t)
                    if a2 == a: break
                    a = a2
                cand.append((a if not at else a, 0 if not at else 1, prio[j], j, tr, t, at, tx))
            a, _, _, j, tr, t, at, tx = min(cand)
            for q in rs(tr, tx): uso[q].append((a, a + t))
            if at: mao = a + t
            livre[j] = a + t; ptr[j] += 1
            blocos.append((a, a + t, tr, at, tx, jobs[j][0]))
        return max(x[1] for x in blocos), blocos
    ps = list(itertools.permutations(range(n))) if n <= 6 else [rnd.sample(range(n), n) for _ in range(tentativas)]
    for p in ps:
        z = roda(p); fim = {}; esp = 0
        for x in sorted(z[1], key=lambda x: x[0]):
            if x[5] is None: continue
            k = x[5].id
            if k in fim and fim[k][1] in "FAS" and not fim[k][2]: esp += max(0, x[0] - fim[k][0] - 8)
            fim[k] = (x[1], x[2], x[3])
        chave = (z[0] + esp * .6, sum(x[1] for x in z[1]))
        if best is None or chave < best[0]: best = (chave, z)
    dur, bl = best[1]
    mao = max(x[1] for x in bl if x[3])
    bl.append((dur, dur + FINAL[0], "B", True, FINAL[1], None)); dur += FINAL[0]
    bl.sort(key=lambda x: (x[0], not x[3]))
    at = sum(x[1] - x[0] for x in bl if x[3])
    # confere: mãos nunca em dois lugares
    A_ = sorted((x[0], x[1]) for x in bl if x[3])
    assert all(p[1] <= q[0] for p, q in zip(A_, A_[1:])), "mãos sobrepostas"
    return dict(dur=dur, ativo=at, blocos=bl, limite=limite)

# ------------------------------------------------------------------ lista de compras
def compra(itens):
    tot = {}
    for rc, m in itens:
        for x in rc.ing:
            if x.d["corr"] is None: continue
            tot[x.k] = tot.get(x.k, 0) + x.g * m
    return tot
def fmtc(k, g):
    d = ING[k]; c = d["compra"]
    if c == "gosto": return "o que tiver em casa"
    if c == "un": n = max(1, math.ceil(g / list(d["un"].values())[0] - .05)); return f"{n} un."
    if c == "alho": n = math.ceil(g / 4 / 10); return f"{n} cabeça{'s' if n > 1 else ''}"
    if c == "maco": n = math.ceil(g / 50); return f"{n} maço{'s' if n > 1 else ''}"
    p = 10 if g < 100 else 50
    gg = math.ceil(g / p - 1e-6) * p; w = f"{gg/1000:g} kg".replace(".", ",") if gg >= 1000 else f"{gg} g"
    if k in ("oleo", "azeite", "leite", "lcoco", "vinagre", "shoyu", "iogurte"): w = w.replace(" kg", " L").replace(" g", " ml")
    m = re.match(r"(pct|lata|vidro|pote|env)(\d+)", c)
    if m:
        n = math.ceil(g / int(m[2]) - .05); nm = {"pct": ("pacote", "pacotes"), "lata": ("lata", "latas"), "vidro": ("vidro", "vidros"), "pote": ("pote", "potes"), "env": ("envelope", "envelopes")}[m[1]]
        tam = f"{int(m[2])//1000} kg" if int(m[2]) >= 1000 else f"{m[2]} " + ("ml" if m[1] == "vidro" else "g")
        return f"{w} · {n} {nm[n > 1]}" if m[1] == "pct" else f"{n} {nm[n > 1]} de {tam}"
    return w
