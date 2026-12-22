import json, pymupdf; from PIL import Image; from base import *
m = json.load(open(SRC / "dados/mapa-principal.json")); d = pymupdf.open(OUT / "produto/domingo-pronto.pdf"); o = OUT / "produto/previa"; o.mkdir(exist_ok=True)
for n, k in (("capa", None), ("cronograma", "d1-familia"), ("receita", "r-escondidinho"), ("lista-de-compras", "l-casal"), ("cardapio", "c-casal"), ("mapa-freezer", "m1-casal"), ("guia", "guia")):
    x = d[m[k] - 1 if k else 0].get_pixmap(dpi=150); im = Image.frombytes("RGB", (x.width, x.height), x.samples); im.save(o / f"{n}.png", optimize=True); print(n, im.size)
