"""Testa o quiz em 390x844: todos os perfis, eventos do Pixel, UTM, economia e rolagem lateral. Rede externa simulada."""
import itertools, json, sys; from base import OUT; from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
URL = (OUT / "quiz/index.html").as_uri() + "?utm_source=meta&utm_campaign=teste&fbclid=abc"
def fluxo(pg, r, fotos=False):
    ev = []; pg.goto(URL); W = lambda: pg.evaluate("document.documentElement.scrollWidth"); assert W() <= 390
    if fotos: pg.wait_for_timeout(700); pg.screenshot(path="../../../q0.png")
    pg.click("#ini")
    for k, x in enumerate(r):
        pg.wait_for_function(f"document.getElementById('cnt').textContent=='{k+1} de 8'"); assert W() <= 390
        if fotos and k == 6: pg.screenshot(path="../../../q1.png")
        for y in (x if isinstance(x, list) else [x]): pg.click(f'.opt[data-i="{y}"]')
        if isinstance(x, list): pg.click("#cont")
    if fotos: pg.wait_for_timeout(1300); pg.screenshot(path="../../../q2.png")
    antes = [c[1] for c in pg.evaluate("fbq.queue.map(a=>[...a])") if c[0] == "track"]
    pg.wait_for_selector("#resultado:not([hidden])", timeout=6000); assert W() <= 390, W()
    return antes
def main():
    with sync_playwright() as p:
        b = p.chromium.launch(); cx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        cx.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file") or "fonts.g" in r.request.url else r.abort())
        esp = [([0,1,0,1,0,0,[0],0], "Casal/Sozinho", "14 porções prontas em cerca de 2 horas", "1 vez em vez de 7"), ([2,1,2,2,1,0,[1,2],1], "Família", "24 porções prontas em cerca de 3 horas", "R$ 420"), ([3,0,3,1,3,1,[0,3],2], "Marmita do trabalho", "10 marmitas prontas em cerca de 2 horas", "R$ 720"), ([2,3,1,0,3,3,[2],0], "Jantar leve", "12 porções prontas em cerca de 2 horas", "R$ 120")]
        pgs = [cx.new_page() for _ in esp]
        for i, (pg, (r, n, l1, l2)) in enumerate(zip(pgs, esp)):
            err = []; pg.on("pageerror", lambda e: err.append(str(e)))
            antes = fluxo(pg, r, i == 1); assert antes == ["PageView"], antes
            assert pg.inner_text("#agora") and pg.inner_text("#vc")
            pg.evaluate("sl.value=sl.max;sl.oninput()"); assert "Pronto" in pg.inner_text("#agora"); pg.evaluate("sl.value=30;sl.oninput()")
            assert pg.evaluate("[...document.querySelectorAll('.bl')].every(b=>b.offsetLeft>=0&&b.offsetLeft+b.offsetWidth<=b.parentNode.offsetWidth+1)")
            pg.click("#gal button"); pg.wait_for_selector("#zoom[open] img"); pg.click("#zoom button"); assert not pg.evaluate("zoom.open"); pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(400)
            t = pg.inner_text("#resultado").replace("\xa0", " "); assert f"Seu plano: Domingo Pronto {n}" in t and l1 in t and l2 in t, t[:300]
            assert pg.is_visible("#l3") == (r[2] > 0)
            ev = [c for c in pg.evaluate("fbq.queue.map(a=>[...a])")]; assert ev[-1][1] == "ViewContent" and ev[-1][2]["value"] == 24.9, ev
            hs = pg.evaluate("[...document.querySelectorAll('a[href*=cakto]')].map(a=>a.href)"); assert len(hs) == 5 and all(h == "https://pay.cakto.com.br/34c8qxy_1524769?utm_source=meta&utm_campaign=teste&fbclid=abc" for h in hs), hs
            pg.evaluate("document.getElementById('sec').scrollIntoView()"); pg.wait_for_timeout(600); bx = pg.locator("#fixo .cta").bounding_box(); assert bx["y"] + bx["height"] <= 844 - 40, bx
            if i == 1:
                pg.wait_for_timeout(500); pg.screenshot(path="../../../q3.png")
                pg.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); pg.wait_for_function("[...document.images].every(i=>i.complete&&i.naturalWidth)")
                pg.evaluate("document.getElementById('fixo').style.display='none'"); pg.screenshot(path=str(OUT / "quiz/print-mobile.png"), full_page=True); pg.evaluate("document.getElementById('fixo').style.display=''")
            pg.evaluate("document.querySelectorAll('a[href*=cakto]').forEach(a=>a.addEventListener('click',e=>e.preventDefault()))"); pg.evaluate("document.querySelector('#fixo .cta').click()")
            ev = pg.evaluate("fbq.queue.map(a=>[...a])"); assert [e[1] for e in ev if e[0] == "track"] == ["PageView", "ViewContent", "InitiateCheckout"], ev
            pg.reload(); pg.wait_for_selector("#resultado:not([hidden])"); assert n in pg.inner_text("#rt"); assert [e[1] for e in pg.evaluate("fbq.queue.map(a=>[...a])") if e[0] == "track"] == ["PageView"]
            pg.click("#refaz"); pg.wait_for_selector("#ini")
            assert not err, err; print("ok", n, "|", l2)
        # voltar mantém a resposta
        pg = cx.new_page(); pg.goto(URL); pg.click("#ini"); pg.click('.opt[data-i="1"]'); pg.wait_for_function("document.getElementById('cnt').textContent=='2 de 8'"); pg.click("#back"); assert pg.locator(".opt.on").count() == 1; print("ok voltar")
        for f in ["acesso/acesso", "acesso/acesso-lancheira", "acesso/acesso-airfryer", "acesso/acesso-8-planos", "upsell/index"]:
            pg.goto((OUT / f"{f}.html").as_uri()); assert pg.evaluate("document.documentElement.scrollWidth") <= 390
            fal = [h for h in pg.evaluate("[...document.querySelectorAll('a[href^=arquivos]')].map(a=>a.getAttribute('href'))") if not (OUT / "acesso" / h).exists()]; print(f, "faltam:", fal)
            if f in ("acesso/acesso", "upsell/index"): pg.wait_for_timeout(500); pg.screenshot(path=f"../../../p-{f.split('/')[0]}.png", full_page=True)
        b.close()
main()
