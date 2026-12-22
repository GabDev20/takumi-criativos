"""3 vídeos 9:16 (A-V, B-V, C-V), 1080x1920, 30 fps, H.264.
Uso: python src/videos.py [A-V B-V C-V] [--voz PASTA] [--saida PASTA]
- Sem voz/<nome>.mp3: tempo estimado pelo texto e só trilha.
- Com voz/<nome>.mp3: o whisper acha o tempo de cada palavra, cenas e legendas se realinham sozinhas
  e a voz entra com a trilha abaixada (-17 dB, método de contagem/src/mux_voz.sh).
Clipes: Pexels (IDs em CENAS), baixados para a pasta de BROLL e fora do git. Fotos: src/fotos (IA, Google Flow)."""
import functools, sys, re, json, difflib, unicodedata, subprocess, wave, pathlib, os, io, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = pathlib.Path(__file__).resolve().parent; O = S.parent/"out"; V = O/"criativos/videos"
BROLL = pathlib.Path(os.environ.get("BROLL", S.parents[2]/"broll")); BROLL.mkdir(exist_ok=True, parents=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
TINTA, CREME, TOMATE, GELO, AMARELO = (30,42,47), (255,248,238), (232,97,60), (220,239,245), (255,210,63)
TOPO, BASE = 250, 1670

@functools.lru_cache(None)
def fonte(arq, tam):
    p = BROLL/f"{arq}.ttf"
    if not p.exists():
        from fontTools.ttLib import TTFont
        f = TTFont(S/f"fonts/{arq}-latin.woff2"); f.flavor = None; f.save(p)
    return ImageFont.truetype(str(p), tam)
P8 = lambda t: fonte("Poppins-800", t); P6 = lambda t: fonte("Poppins-600", t)

# ------------------------------------------------------------------ roteiros
# cada bloco: (fala, [(palavra-âncora ou None, cena)], título na tela, linha de apoio)
C = lambda i, ss=0, rec=(.5, .5, 1): ("clipe", i, ss, rec)   # rec = (centro x, centro y, largura) do recorte
F = lambda n, a, b: ("foto", n, a, b)          # a, b = (centro x, centro y, largura) em fração da foto: do quadro a ao quadro b
CTA_A, CTA_B, CTA_C = ("fone", ["quiz", "cronograma", "lista"]), ("fone", ["economia"]), ("fone", ["quiz", "cardapio"])
CENAS = {
"A-V": [
  ("Cozinha uma vez, no domingo, e não pensa mais em comida até sexta.", [(None, C(35095287, 0)), ("não pensa", F("freezer", (.5,.6,1), (.5,.62,.86)))], "COZINHE 1 VEZ.\nCOMA A SEMANA TODA.", ""),
  ("Olha esse escondidinho de frango com mandioquinha. Doura o frango com cebola e páprica. Cozinha a mandioquinha. Aí é só desfiar, amassar e montar em pote raso. Porciona ainda morno e cola a etiqueta com a data, tá?",
   [(None, C(9573584, 0)), ("Doura", C(6161934, 1)), ("cebola", C(37490595, 3)), ("Cozinha", C(37876543, 6, (.78,.5,.55))), ("desfiar,", F("montagem", (.5,.55,1), (.5,.58,.84))), ("Porciona", F("freezer", (.62,.66,.8), (.62,.66,.62))), ("etiqueta", F("freezer", (.33,.655,.42), (.33,.655,.34)))], "", "Receita do plano"),
  ("E o segredo nem é a receita, viu? É a ordem. Forno, fogão e airfryer, tudo ao mesmo tempo.", [(None, ("tres",))], "FORNO + FOGÃO +\nAIRFRYER JUNTOS", ""),
  ("Faz o teste, leva um minutinho. Você recebe o seu plano de 14 dias, com a lista de compras e o passo a passo do domingo. É só tocar em Saiba mais.", [(None, CTA_A)], "TESTE DE 1 MINUTO →\nSEU PLANO DE 14 DIAS", "")],
"B-V": [
  ("Quanto custa a sua semana de delivery? Vem, faz a conta comigo.", [(None, C(34145268, 0))], "QUANTO CUSTA A SUA\nSEMANA DE DELIVERY?", ""),
  ("Cinco jantares de quarenta e cinco reais, dá duzentos e vinte e cinco por semana. Por mês? Quase mil.", [(None, ("conta",))], "", ""),
  ("Agora, feito em casa, num domingo, a mesma comida custa uma fração disso. E já fica pronta no freezer.", [(None, C(37490595, 3)), ("domingo,", C(6161934, 1)), ("custa", C(6158088, 0)), ("já", F("freezer", (.5,.62,1), (.5,.64,.8)))], "", ""),
  ("Faz o teste de um minuto. Ele calcula a sua economia e monta o seu plano. Toca em Saiba mais.", [(None, CTA_B)], "O TESTE CALCULA\nA SUA ECONOMIA", "")],
"C-V": [
  ("Sete da noite. Você chegou cansada, e tá todo mundo com fome.", [(None, C(7646797, 0))], "19H.\nCHEGOU CANSADA.", ""),
  ("Aí você abre o freezer, pega o pote do dia, e é só esquentar na airfryer.", [(None, F("freezer", (.5,.5,1), (.5,.62,.8))), ("pega", F("freezer", (.33,.48,.5), (.33,.48,.4))), ("esquentar", F("airfryer", (.5,.5,1), (.5,.55,.82)))], "", ""),
  ("Comida de verdade na mesa. E foi você que fez, lá no domingo.", [(None, F("jantar", (.36,.8,.48), (.36,.8,.4))), ("mesa.", C(20521672, 0, (.5,1,.7)))], "", ""),
  ("Faz o teste, é um minuto, e recebe o seu plano de 14 dias. Toca em Saiba mais.", [(None, CTA_C)], "MONTE O SEU\nDOMINGO PRONTO", "")],
}
RODAPE = {"B-V": "Valores ilustrativos."}

# ------------------------------------------------------------------ tempo das palavras
def norm(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
def estimado(blocos, folga=.2):
    t, w = .15, []
    for fala, *_ in blocos:
        for p in fala.split():
            d = (len(p)+1)/15.2; w.append([p, t, t+d]); t += d + (.38 if p[-1] in ".?!" else .16 if p[-1] in ",:" else 0)
        t += folga
    return w, t
def whisper(blocos, mp3):
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg","-loglevel","error","-i",str(mp3),"-ar","16000","-ac","1","-f","s16le","-"], capture_output=True).stdout
    a = np.frombuffer(raw, "int16").astype("float32")/32768
    segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(a, language="pt", word_timestamps=True)
    ow = [(norm(x.word), x.start+.25, x.end+.25) for s in segs for x in s.words]   # a voz entra 0,25 s depois
    ps = [p for b in blocos for p in b[0].split()]; t = [None]*len(ps)
    for m in difflib.SequenceMatcher(None, [norm(p) for p in ps], [o[0] for o in ow], autojunk=False).get_matching_blocks():
        for k in range(m.size): t[m.a+k] = ow[m.b+k][1:]
    print(f"  whisper: {sum(x is not None for x in t)}/{len(ps)} palavras casadas")
    fim = len(a)/16000+.25; i = 0
    while i < len(ps):                                    # reparte os buracos (números por extenso etc.)
        if t[i] is None:
            j = i
            while j < len(ps) and t[j] is None: j += 1
            a0 = t[i-1][1] if i else .25; b0 = t[j][0] if j < len(ps) else fim; L = [len(ps[k])+1 for k in range(i, j)]; c = a0
            for k, l in zip(range(i, j), L): d = (b0-a0)*l/sum(L); t[k] = (c, c+d); c += d
            i = j
        else: i += 1
    return [[p, *x] for p, x in zip(ps, t)], fim

# ------------------------------------------------------------------ fontes de imagem
def baixa(i):
    f = BROLL/f"{i}.mp4"
    if not f.exists(): subprocess.run(["curl","-sL","-o",str(f),f"https://www.pexels.com/pt-br/download/video/{i}/?fps=30&h={H}&w={W}"], check=True)
    return f
class Clipe:
    def __init__(s, i, ss, dur, w=W, h=H, rec=(.5, .5, 1)):
        f = baixa(i); tot = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(f)],capture_output=True,text=True).stdout)
        ss = max(0, min(ss, tot-dur-.1)); vel = min(1, (tot-ss-.05)/dur); s.n = w*h*3; s.w, s.h = w, h
        cx, cy, l = rec; cr = "" if l == 1 else f"crop=iw*{l}:ih*{l}:iw*{min(max(cx-l/2, 0), 1-l)}:ih*{min(max(cy-l/2, 0), 1-l)},"
        vf = cr+f"setpts=PTS/{vel:.4f},fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}"
        s.p = subprocess.Popen(["ffmpeg","-loglevel","error","-ss",str(ss),"-i",str(f),"-an","-vf",vf,"-f","rawvideo","-pix_fmt","rgb24","-"], stdout=subprocess.PIPE); s.u = None
    def quadro(s, k):
        b = s.p.stdout.read(s.n)
        if len(b) == s.n: s.u = Image.frombytes("RGB", (s.w, s.h), b)
        return s.u.copy()
    def fecha(s): s.p.stdout.close(); s.p.kill(); s.p.wait()
class Foto:
    def __init__(s, n, a, b, dur, w=W, h=H): s.im = Image.open(S/f"fotos/{n}.jpg").convert("RGB"); s.a, s.b, s.d, s.w, s.h = a, b, dur, w, h
    def quadro(s, k):
        q = min(1, k/FPS/s.d); cx, cy, l = [x+(y-x)*q for x, y in zip(s.a, s.b)]; iw, ih = s.im.size; lw = l*iw; lh = lw*s.h/s.w
        if lh > ih: lh = ih; lw = lh*s.w/s.h
        x = min(max(cx*iw-lw/2, 0), iw-lw); y = min(max(cy*ih-lh/2, 0), ih-lh)
        return s.im.transform((s.w, s.h), Image.AFFINE, (lw/s.w, 0, x, 0, lh/s.h, y), Image.BICUBIC)   # subpixel: não treme
    def fecha(s): pass
class Tres:
    ROT = ("FORNO", "FOGÃO", "AIRFRYER")
    def __init__(s, dur):
        h = 432; s.h = h; s.y0 = 560-20; s.p = [Clipe(6158088, 0, dur, W, h), Clipe(6247893, 0, dur, W, h), Foto("airfryer", (.5,.57,1), (.5,.57,.92), dur, W, h)]
    def quadro(s, k):
        im = Image.new("RGB", (W, H), TINTA); d = ImageDraw.Draw(im); h = 290
        for j, p in enumerate(s.p):
            q = p.quadro(k).crop((0, 61, W, 61+h)); y = 545+j*(h+12); im.paste(q, (0, y))
            f = P8(44); tw = d.textlength(s.ROT[j], f); d.rounded_rectangle((40, y+24, 40+tw+48, y+24+72), 20, fill=TOMATE); d.text((64, y+60), s.ROT[j], TINTA, f, anchor="lm")
        return im
    def fecha(s): [p.fecha() for p in s.p]
class Conta:
    def __init__(s, dur, marcos): s.bg = Clipe(34145272, 0, dur) if (BROLL/"34145272.mp4").exists() else None; s.m = marcos
    def quadro(s, k):
        t = k/FPS; im = Image.new("RGB", (W, H), GELO); d = ImageDraw.Draw(im)
        d.rounded_rectangle((80, 300, 1000, 1190), 48, fill="white"); d.text((140, 350), "Delivery", TINTA, P8(84))
        L = [("5 jantares", P8(92), TINTA, 500), ("× R$\u00a045", P8(92), TINTA, 630)]
        for (x, f, c, y), m in zip(L, s.m[:2]):
            if t >= m: d.text((940, y), x, c, f, anchor="ra")
        for x in range(140, 940, 34): d.line((x, 785, x+18, 785), (150,160,165), 5)
        if t >= s.m[2]: d.text((940, 820), "= R$\u00a0225", TOMATE, P8(150), anchor="ra"); d.text((940, 1010), "por semana", TINTA, P8(60), anchor="ra")
        d.text((140, 1105), "(exemplo)", (90,102,108), P6(44))
        return im
    def fecha(s): pass
class Fone:
    """Celular com telas reais do quiz e páginas reais do plano."""
    def __init__(s, telas, dur):
        s.d = dur; s.t = []; q = Image.open(O/"quiz/print-mobile.png").convert("RGB")
        for n in telas:
            if n in ("quiz", "economia"): im = q
            else: im = Image.open(O/f"produto/previa/{ {'lista':'lista-de-compras'}.get(n,n)}.png").convert("RGB")
            s.t.append((n, im.resize((560, round(im.height*560/im.width)), Image.LANCZOS)))
    def quadro(s, k):
        im = Image.new("RGB", (W, H), CREME); t = k/FPS; n = len(s.t); j = min(n-1, int(t/(s.d/n))); u = t-j*s.d/n; nome, te = s.t[j]
        q = min(1, u/(s.d/n)); q = q*q*(3-2*q); vis = 740 if nome in ("quiz","economia") else min(740, te.height)
        a, b = {"economia": (0, 40), "quiz": (0, 330)}.get(nome, (0, max(0, te.height-740)*.25)); y = a+(b-a)*q
        c = te.transform((560, 740), Image.AFFINE, (1, 0, 0, 0, 1, y), Image.BICUBIC)
        e = 1-(1-min(1, t/.35))**3; y0 = round(550+(1-e)*60); d = ImageDraw.Draw(im)
        d.rounded_rectangle((240, y0, 840, y0+780), 52, fill=TINTA); m = Image.new("L", (560, 740), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 559, 739), 36, fill=255); im.paste(c, (260, y0+20), m)
        return im
    def fecha(s): pass

# ------------------------------------------------------------------ textos
def contorno(d, xy, x, f, c, st=9): d.text(xy, x, c, f, anchor="lm", stroke_width=st, stroke_fill=TINTA)
def grupos(w):
    g, a = [], []
    for i, (p, *_ ) in enumerate(w):
        a.append(i)
        if len(a) == 4 or sum(len(w[k][0])+1 for k in a) >= 19 or p[-1] in ".,:?!": g.append(a); a = []
    if a: g.append(a)
    return g
def legenda(im, w, g, t, y=1420):
    i = max([k for k, x in enumerate(w) if x[1] <= t+1e-6], default=0); gr = next(x for x in g if i in x); d = ImageDraw.Draw(im); ps = [w[k][0].upper().strip(",:;") for k in gr]; ps = [p.rstrip(".") for p in ps]
    f = P8(88); sp = d.textlength(" ", f)+6; larg = [d.textlength(p, f) for p in ps]; lin, a, x = [], [], 0
    for k, l in enumerate(larg):
        if a and x+l > 930: lin.append(a); a = []; x = 0
        a.append(k); x += l+sp
    lin.append(a)
    if len(lin) == 2:                                     # quebra equilibrada, sem palavra solta
        soma = lambda L: sum(larg[k] for k in L)+sp*(len(L)-1); n = len(ps)
        lin = min(([list(range(q)), list(range(q, n))] for q in range(1, n)), key=lambda z: max(map(soma, z)))
    y0 = y-(len(lin)-1)*52; cx = []
    for q, L in enumerate(lin):
        tw = sum(larg[k] for k in L)+sp*(len(L)-1); x = (W-tw)/2; cx += [x, x+tw]
        for k in L: contorno(d, (x, y0+q*104), ps[k], f, AMARELO if gr[k] == i else (255,255,255), 11); x += larg[k]+sp
    return min(cx), max(cx), y0-60, y0+(len(lin)-1)*104+60
def titulo(im, txt, claro):
    d = ImageDraw.Draw(im); L = txt.split("\n"); t = 104
    while max(d.textlength(l.replace('→', 'MM'), P8(t)) for l in L) > 940: t -= 2
    f = P8(t); y = 330
    for l in L:
        seta = l.endswith(" →"); l = l.removesuffix(" →"); x = (W-d.textlength(l, f)-(100 if seta else 0))/2
        if seta: a = x+d.textlength(l, f)+34; d.line((a, y, a+44, y), TOMATE, 14); d.polygon([(a+40, y-26), (a+74, y), (a+40, y+26)], TOMATE)
        if claro: d.text((x, y), l, TINTA, f, anchor="lm")
        else: contorno(d, (x, y), l, f, (255,255,255), 12)
        y += round(t*1.12)
    return t
SOMBRA = None
def sombra(im):
    global SOMBRA
    if SOMBRA is None:
        a = np.zeros((H, W), "uint8"); y = np.arange(H)[:, None]; a[:] = np.clip(np.maximum((760-y)/760*120, 120*np.exp(-((y-1420)/230.)**2)), 0, 130).astype("uint8"); SOMBRA = Image.fromarray(a)
    im.paste(Image.new("RGB", (W, H), (12, 18, 20)), (0, 0), SOMBRA); return im

def trilha(seg, path, bpm=96):
    """Trilha original leve, gerada aqui: dedilhado, baixo macio e shaker."""
    n = int(seg*SR); o = np.zeros(n+4*SR); b = 60/bpm; rng = np.random.default_rng(5); hz = lambda m: 440*2**((m-69)/12)
    def add(x, at): p = int(at*SR); e = min(len(o), p+len(x)); o[p:e] += x[:e-p]
    tk = np.arange(int(1.1*SR))/SR; ac = [[60,64,67,71],[57,60,64,67],[53,57,60,64],[55,59,62,65]]
    pl = lambda m: (np.sin(2*np.pi*hz(m)*tk)+.35*np.sin(4*np.pi*hz(m)*tk)+.12*np.sin(6*np.pi*hz(m)*tk))*np.exp(-tk*4.5)*np.minimum(1, tk/.004)
    t, k = 0, 0
    while t < seg:
        a = ac[k % 4]
        for q, j in enumerate((0,2,1,3,2,1,3,2)): add(pl(a[j]+12*(q in (3,6)))*.16, t+q*b/2)
        for q in (0, 1.5, 2): add(np.sin(2*np.pi*hz(a[0]-24)*tk)*np.exp(-tk*3.2)*np.minimum(1, tk/.01)*.34, t+q*b)
        for q in range(8): x = np.diff(rng.standard_normal(int(.05*SR)), prepend=0)*np.exp(-np.arange(int(.05*SR))/SR*80); add(x*(.05 if q % 2 else .025), t+q*b/2)
        t += 4*b; k += 1
    o = o[:n]; f = int(SR*1.2); o[-f:] *= np.linspace(1, 0, f); o = o/np.abs(o).max()*.5
    with wave.open(str(path), "w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype("int16").tobytes())

# ------------------------------------------------------------------ montagem
def acha(w, i0, i1, anc):
    a = [norm(x) for x in anc.split()]
    for k in range(i0, i1):
        if [norm(x[0]) for x in w[k:k+len(a)]] == a: return k
    raise SystemExit(f"âncora não achada: {anc}")
def monta(nome, voz, saida):
    bl = CENAS[nome]; mp3 = voz/f"{nome}.mp3"; tem = mp3.exists(); print(nome, "com voz" if tem else "sem voz")
    w, fim = (whisper(bl, mp3) if tem else estimado(bl, .7 if nome == "C-V" else .2)); dur = round(fim+2, 1) if tem else max({"A-V": 30, "B-V": 25, "C-V": 25}[nome], round(fim+1.6, 1)); g = grupos(w)
    cor, i0, bls = [], 0, []
    for fala, cs, tit, ap in bl:
        i1 = i0+len(fala.split()); t0 = 0 if i0 == 0 else w[i0][1]-.12; bls.append([t0, tit, ap, i0, i1])
        for anc, c in cs: cor.append([t0 if anc is None else w[acha(w, i0, i1, anc)][1]-.08, c, i0, i1])
        i0 = i1
    saida.mkdir(parents=True, exist_ok=True); tmp = BROLL/f"{nome}-mudo.mp4"; N = int(dur*FPS); log = open(BROLL/f"{nome}.log", "w")
    enc = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-an","-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-r",str(FPS),str(tmp)], stdin=subprocess.PIPE, stderr=log)
    at, j, folhas, ruim = None, -1, [], []
    for k in range(N):
        t = k/FPS
        if j+1 < len(cor) and t >= cor[j+1][0]-1e-6 or at is None:
            j += 1; at and at.fecha(); f = cor[j+1][0] if j+1 < len(cor) else dur; dd = f-cor[j][0]+.1; c = cor[j][1]; kk = 0
            if c[0] == "clipe": at = Clipe(c[1], c[2], dd, rec=c[3])
            elif c[0] == "foto": at = Foto(c[1], c[2], c[3], dd)
            elif c[0] == "tres": at = Tres(dd)
            elif c[0] == "fone": at = Fone(c[1], dd)
            else: a = cor[j][2]; at = Conta(dd, [w[x][1]-cor[j][0] for x in (a, a+2, acha(w, a, cor[j][3], "duzentos"))])
        im = at.quadro(kk); kk += 1; liso = c[0] in ("conta", "fone"); esc = c[0] == "tres"
        if not liso and not esc: im = sombra(im)
        B = [b for b in bls if b[0] <= t+1e-6][-1]
        if B[1]: titulo(im, B[1], liso)
        if B[2]:
            d = ImageDraw.Draw(im); f = P8(42); tw = d.textlength(B[2], f); d.rounded_rectangle((60, 268, 108+tw, 346), 22, fill=TOMATE); d.text((84, 307), B[2], TINTA, f, anchor="lm")
        x0, x1, y0, y1 = legenda(im, w, g, t+.1, 1556 if esc else 1480 if liso else 1420)
        if nome in RODAPE:
            d = ImageDraw.Draw(im); f = P6(38)
            if liso: d.text((W/2, 1630), RODAPE[nome], TINTA, f, anchor="mm")
            else: tw = d.textlength(RODAPE[nome], f)/2; d.rounded_rectangle((W/2-tw-24, 1600, W/2+tw+24, 1660), 18, fill=TINTA); d.text((W/2, 1630), RODAPE[nome], "white", f, anchor="mm")
        if x0 < 40 or x1 > 1040 or y0 < TOPO or y1 > BASE: ruim.append((round(t, 1), x0, x1, y0, y1))
        if k == 0 or k % (2*FPS) == 0: folhas.append((t, im.resize((270, 480), Image.LANCZOS)))
        if k == 0: im.save(BROLL/f"{nome}-q0.png")
        enc.stdin.write(im.tobytes())
    at.fecha(); enc.stdin.close(); assert enc.wait() == 0, "ffmpeg"
    wav = BROLL/f"{nome}-trilha.wav"; trilha(dur, wav); alvo = saida/f"{nome}.mp4"
    if tem: au = ["-i", str(mp3), "-filter_complex", "[2:a]aresample=44100,adelay=250:all=1,loudnorm=I=-15:TP=-1.5:LRA=11[vz];[1:a]volume=0.14[tr];[tr][vz]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9:level=0[a]"]
    else: au = ["-filter_complex", "[1:a]volume=0.5[a]"]
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(tmp),"-i",str(wav),*au,"-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-ar","44100","-b:a","160k","-t",str(dur),"-movflags","+faststart",str(alvo)], check=True)
    col = 7; lin = -(-len(folhas)//col); fo = Image.new("RGB", (col*280+10, lin*510+10), (40,40,40)); d = ImageDraw.Draw(fo)
    for q, (t, im) in enumerate(folhas): x, y = 10+q%col*280, 28+q//col*510; fo.paste(im, (x, y)); d.text((x, y-22), f"{t:.0f} s", "white", P6(16))
    fo.save(saida/f"{nome}-quadros.png"); print("  ", dur, "s | legenda fora da área:", ruim[:3] or "nenhuma")
    if dur > 40: print("   AVISO: passou de 40 s. Gere a voz um pouco mais rápida.")

if __name__ == "__main__":
    a = sys.argv[1:]; op = lambda n, p: pathlib.Path(a[a.index(n)+1]) if n in a else p
    voz, saida = op("--voz", V/"voz"), op("--saida", V); (V/"voz").mkdir(parents=True, exist_ok=True)
    for n in CENAS: (V/f"voz/{n}.txt").write_text("\n\n".join(b[0] for b in CENAS[n])+"\n", "utf8")
    for n in [x for x in a if x in CENAS] or CENAS: monta(n, voz, saida)
