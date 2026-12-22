"""Capas quadradas (1080x1080) dos 4 produtos na Cakto. Uso: python src/capas_cakto.py
A Cakto corta em paisagem na lista: título e foto ficam na faixa central (y 236 a 843)."""
import pathlib
from playwright.sync_api import sync_playwright
S=pathlib.Path(__file__).resolve().parent; O=S.parent/'out/cakto'; O.mkdir(parents=True,exist_ok=True)
F=(S/'fonts').as_uri(); P=(S/'fotos').as_uri()
face=lambda n,a,p:f"@font-face{{font-family:{n};font-weight:{p};src:url({F}/{a}-latin.woff2)}}"
CSS=face('Poppins','Poppins-800',800)+face('Poppins','Poppins-600',600)+"""*{margin:0;box-sizing:border-box}
body{width:1080px;height:1080px;position:relative;overflow:hidden;font-family:Poppins;color:#1E2A2F}
.m{position:absolute;left:64px;top:76px;font:800 40px/1 Poppins;letter-spacing:.09em}h1{position:absolute;left:60px;right:40px;top:196px;font:800 112px/1.04 Poppins;letter-spacing:-.03em}
.f{position:absolute;left:0;right:0;top:470px;bottom:0;overflow:hidden}.f img{position:absolute;width:100%;left:0}
.r{position:absolute;left:0;right:0;bottom:0;background:#1E2A2F;color:#FFF8EE;font:600 42px/1.25 Poppins;padding:30px 60px 34px}.r b{color:#FFD23F;font-weight:800}"""
C=[('domingo-pronto','freezer',700,'#DCEFF5','#1E2A2F','Plano Freezer<br>de 14 dias','DOMINGO PRONTO','<b>60 receitas</b> + lista de compras'),
 ('lancheira-congelada','lancheira',860,'#FFD9A0','#1E2A2F','Lancheira<br>Congelada','DOMINGO PRONTO','<b>40 lanches</b> para escola e trabalho'),
 ('freezer-airfryer','airfryer',640,'#E8613C','#1E2A2F','Do Freezer<br>para a Airfryer','DOMINGO PRONTO','<b>30 receitas</b> com tempo e temperatura'),
 ('mais-8-planos','montagem',650,'#FFF8EE','#1E2A2F','+8 Planos<br>de 14 dias','DOMINGO PRONTO','<b>16 domingos</b> minuto a minuto')]
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1080})
    for n,f,y,bg,c,t,m,r in C:
        h=S/'_c.html'; h.write_text(f"<meta charset=utf-8><style>{CSS}body{{background:{bg}}}</style><div class=m>{m}</div><h1>{t}</h1><div class=f><img src='{P}/{f}.jpg' style='top:{-y}px'></div><div class=r>{r}</div>",'utf8')
        g.goto(h.as_uri()); g.evaluate('document.fonts.ready'); g.screenshot(path=O/f'{n}.jpg',type='jpeg',quality=92); h.unlink()
        w=g.evaluate("(()=>{const r=document.createRange();r.selectNodeContents(document.querySelector('h1'));return Math.max(...[...r.getClientRects()].map(x=>x.right))})()"); print(n,w); assert w<1040
    b.close()
