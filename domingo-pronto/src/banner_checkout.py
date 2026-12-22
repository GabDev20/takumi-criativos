"""Banners do checkout da Cakto (computador 1980x420 e celular 1080x620). Uso: python src/banner_checkout.py"""
import pathlib
from playwright.sync_api import sync_playwright
S=pathlib.Path(__file__).resolve().parent; O=S.parent/'out/cakto'
F=(S/'fonts').as_uri(); P=(S/'fotos').as_uri()
face=lambda n,a,p:f"@font-face{{font-family:{n};font-weight:{p};src:url({F}/{a}-latin.woff2)}}"
CSS=face('Poppins','Poppins-800',800)+face('Poppins','Poppins-600',600)+"""*{margin:0;box-sizing:border-box}
body{position:relative;overflow:hidden;font-family:Poppins;background:#DCEFF5;color:#1E2A2F}.i{position:absolute;overflow:hidden}.i img{position:absolute;left:0;width:100%}
.t{position:absolute}small{display:block;font-weight:800;letter-spacing:.09em}h1{font-weight:800;letter-spacing:-.03em;line-height:1.06}
.s{display:flex;gap:16px}.s b{background:#1E2A2F;color:#FFF8EE;border-radius:99px;white-space:nowrap;font-weight:600}.s b:first-child{background:#E8613C;color:#1E2A2F;font-weight:800}"""
T="<small>DOMINGO PRONTO</small><h1>Cozinhe no domingo.<br>Coma bem a semana toda.</h1>"
A=dict(desk=(1980,420,f"""<style>small{{font-size:28px;margin-bottom:14px}}h1{{font-size:76px}}.s{{margin-top:30px}}.s b{{font-size:31px;padding:13px 28px}}</style>
<div class=i style='right:0;top:0;width:700px;height:420px'><img src='{P}/freezer.jpg' style='top:-470px'></div><div class=t style='left:70px;top:46px'>{T}<div class=s><b>R$ 24,90, uma vez só</b><b>7 dias de garantia</b><b>Chega no e-mail</b></div></div>"""),
 cel=(1080,560,f"""<style>small{{font-size:32px;margin-bottom:12px}}h1{{font-size:70px}}.s{{gap:14px}}.s b{{font-size:35px;padding:14px 26px}}</style>
<div class=i style='left:0;right:0;top:258px;height:302px'><img src='{P}/freezer.jpg' style='top:-805px'></div><div class=t style='left:50px;top:38px'>{T}</div>
<div class='t s' style='left:50px;bottom:30px'><b>R$ 24,90, uma vez só</b><b>7 dias de garantia</b></div>"""))
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,(w,h,html) in A.items():
        g=b.new_page(viewport={'width':w,'height':h}); f=S/'_b.html'; f.write_text(f"<meta charset=utf-8><style>{CSS}body{{width:{w}px;height:{h}px}}</style>{html}",'utf8')
        g.goto(f.as_uri()); g.evaluate('document.fonts.ready'); g.screenshot(path=O/f'banner-{n}.jpg',type='jpeg',quality=92); f.unlink()
        print(n,g.evaluate("[...document.querySelectorAll('h1,.s b:last-child')].map(e=>Math.round(e.getBoundingClientRect().right))"))
    b.close()
