"""12 estáticos (A a F em feed 1080x1350 e stories 1080x1920). Uso: python src/estaticos.py
Fotos em src/fotos/ geradas por IA (Google Flow). Stories: nada de texto nos 250 px do topo e da base."""
import pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
S=pathlib.Path(__file__).resolve().parent; O=S.parent/'out/criativos/estaticos'; O.mkdir(parents=True,exist_ok=True)
F=(S/'fonts').as_uri(); P=(S/'fotos').as_uri()
def face(n,arq,p): return ''.join(f"@font-face{{font-family:{n};font-weight:{p};src:url({F}/{arq}-{x}.woff2);unicode-range:{u}}}" for x,u in(('latin','U+0-FF,U+2000-206F,U+20AC,U+2212'),('latin-ext','U+100-2AF')))
CSS=face('Poppins','Poppins-800',800)+face('Poppins','Poppins-600',600)+face('Inter','Inter-400-800','400 800')+"""
*{margin:0;box-sizing:border-box}body{position:relative;overflow:hidden;background:#FFF8EE;color:#1E2A2F;font-family:Inter}
.f{position:absolute;left:0;width:100%}.a{position:absolute}h1{font:800 96px/1.06 Poppins;letter-spacing:-.025em}
.p{background:#1E2A2F;color:#FFF8EE;font:600 38px/1.3 Poppins}.p b{color:#FFD23F;font-weight:800}
"""
NB='\u00a0'
def foto(n,y): return f"<img class=f src='{P}/{n}.jpg' style='top:{-y}px'>"
def pe(html,story):
    st="left:60px;right:60px;top:1406px;border-radius:30px;padding:30px 44px" if story else "left:0;right:0;bottom:0;padding:26px 60px 30px"
    return f"<div class='a p' style='{st}' data-t>{html}</div>"
def A(s):
    t="top:268px" if s else "top:46px"
    return foto('freezer',0 if s else 262)+f"<h1 class=a data-t style='left:64px;{t};font-size:98px'>Sua semana<br>inteira cabe aqui.</h1>"+pe("Plano de 14 dias + lista de compras<br><b>Faça o teste de 1 minuto</b>",s)
def C(s):
    h=("<h1 class=a data-t style='left:64px;top:262px;font-size:100px'>19h. O jantar<br>já está feito.</h1>" if s else
       "<h1 class=a data-t style='left:60px;top:44px;font-size:92px'>19h.<br>O jantar<br>já está<br>feito.</h1>")
    return foto('jantar',0 if s else 470)+h+(f"<div class='a p' data-t style='left:64px;top:510px;border-radius:26px;padding:26px 34px;font-size:36px'>Você cozinhou no<br>domingo. É só<br>esquentar.<br><b>Faça o teste de<br>1{NB}minuto.</b></div>" if s else pe("Você cozinhou no domingo. É só esquentar.<br><b>Faça o teste de 1 minuto.</b>",s))
def B(s):
    y=262 if s else 50
    k=1.13 if s else 1.02
    return f"""<style>body{{background:#DCEFF5}}.n{{background:#fff;left:90px;right:90px;top:{y}px;padding:{int(54*k)}px 60px {int(70*k)}px;box-shadow:0 24px 60px #1E2A2F2b;
 clip-path:polygon(0 0,100% 0,100% calc(100% - 24px),{','.join(f'{100-i*2.5:.1f}% calc(100% - {0 if i%2 else 24}px)' for i in range(1,40))},0 calc(100% - 24px))}}
 .l{{display:flex;justify-content:space-between;font:600 {int(50*k)}px/1.5 Inter}}.d{{border-top:5px dashed #1E2A2F55;margin:{int(26*k)}px 0}}
 .t{{position:relative;font:800 148px/1.1 Poppins;letter-spacing:-.04em;white-space:nowrap;display:inline-block}}.t small{{font-size:.42em;letter-spacing:-.02em}}
 .t:after{{content:'';position:absolute;left:-16px;right:-16px;top:50%;height:16px;border-radius:9px;background:#D62828;transform:rotate(-5deg)}}</style>
 <div class='a n' data-t><div style='font:800 {int(66*k)}px/1.1 Poppins'>Delivery</div><div class=d></div>
 <div class=l><span>5 jantares</span><span>×{NB}R${NB}45</span></div><div class=d></div>
 <div style='text-align:center'><span class=t>R${NB}225<small>/semana</small></span></div></div>
 <h1 class=a data-t style='left:64px;right:64px;top:{y+int(590*k)}px;text-align:center;font-size:{int(86*k)}px'><span style='color:#E8613C'>Domingo Pronto:</span><br>cozinhe 1 vez<br>e congele</h1>
 <div class=a data-t style='left:90px;right:90px;top:{y+int(925*k)}px;background:#E8613C;color:#1E2A2F;border-radius:999px;text-align:center;font:800 {int(50*k)}px/1.2 Poppins;padding:{int(34*k)}px 20px'>Quanto você economiza?<br>Faça o teste</div>
 <div class=a data-t style='left:0;right:0;top:{y+int(1140*k)}px;text-align:center;font:600 34px Inter'>Exemplo ilustrativo.</div>"""
def painel(n,y,titulo,rod,s,cor):
    h=590 if s else 340
    return foto(n,y)+f"<div class=a style='left:0;right:0;top:0;height:{h}px;background:{cor}'></div><h1 class=a data-t style='left:64px;top:{h-268}px;font-size:92px'>{titulo}</h1>"+pe(rod,s)
def D(s): return painel('airfryer',-90 if s else 150,"Do freezer para<br>a airfryer.","Você cozinhou no domingo.<br><b>Faça o teste de 1 minuto</b>",s,'#FFD9A0')
def E(s): return painel('montagem',0 if s else 290,"1 domingo.<br>14 porções prontas.","Plano para casal: 7 jantares para 2<br><b>Faça o teste de 1 minuto</b>",s,'#FFF8EE')
def G(s):
    y=262 if s else 60; g=150 if s else 128
    L=(('Forno','assa sozinho','#E8613C'),('Fogão','cozinha ao lado','#F2A65A'),('Airfryer','doura o resto','#DCEFF5'),('Você','porciona e etiqueta','#FFF8EE'))
    li=''.join(f"<div class=a data-t style='left:64px;right:64px;top:{y+400+i*g}px;height:{g-18}px;border-radius:24px;background:{c};color:#1E2A2F;padding:0 40px;display:flex;align-items:center;justify-content:space-between'><b style='font:800 50px Poppins'>{a}</b><span style='font:600 40px Inter'>{b}</span></div>" for i,(a,b,c) in enumerate(L))
    return f"<style>body{{background:#1E2A2F}}</style><h1 class=a data-t style='left:64px;top:{y}px;color:#FFF8EE;font-size:96px'>O segredo<br>não é a receita.<br><span style='color:#FFD23F'>É a ordem.</span></h1>"+li+f"<div class=a data-t style='left:64px;right:64px;top:{y+400+4*g+30}px;color:#FFF8EE;font:600 42px/1.4 Poppins'>O domingo, minuto a minuto.<br><b style='color:#FFD23F;font-weight:800'>Faça o teste de 1 minuto</b></div>"
with sync_playwright() as p:
    b=p.chromium.launch(); L=[]
    for n,f in(('A-E',A),('B-E',B),('C-E',C),('D-E',D),('E-E',E),('F-E',G)):
        for tag,h in(('feed',1350),('stories',1920)):
            pg=b.new_page(viewport={'width':1080,'height':h}); tmp=S/'_t.html'
            tmp.write_text(f"<meta charset=utf-8><style>{CSS}body{{width:1080px;height:{h}px}}</style>"+f(h==1920),'utf8')
            pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready")
            r=pg.evaluate("[...document.querySelectorAll('[data-t]')].map(e=>{const g=document.createRange();g.selectNodeContents(e);const q=[...g.getClientRects()];return [e.innerText.slice(0,22),Math.round(Math.min(...q.map(c=>c.left))),Math.round(Math.max(...q.map(c=>c.right))),Math.round(e.getBoundingClientRect().top),Math.round(e.getBoundingClientRect().bottom)]})")
            lim=(250,1670) if h==1920 else (0,1350)
            ruim=[x for x in r if x[3]<lim[0] or x[4]>lim[1] or x[1]<40 or x[2]>1040]
            a=O/f'{n}-{tag}.png'; pg.screenshot(path=a); L.append(a); tmp.unlink(); pg.close(); print(a.name,'FORA' if ruim else 'ok',ruim or r)
    b.close()
im=Image.new('RGB',(6*430+70,1580),'#888')
for i,a in enumerate(L):
    t=Image.open(a).convert('RGB'); t.thumbnail((420,760)); im.paste(t,(10+i%6*440,20+i//6*780))
im.save(O/'contato.png')
