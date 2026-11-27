"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Letreiro grande (vetor), o que é, onde fica, 2 selos verdadeiros (4.9 no Google, 5.0 no Treatwell)
e duas fotos reais do trabalho da Louise em arco. JPEG abaixo de 300 KB."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import logo  # noqa: E402

MARCA = logo.svg(rotulo="")
IMG = (HERE.parent / "img").as_uri()
ESTR = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4L2.8 9.5l6.4-.8z"/></svg>'
BRILHO = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 1.5Q13.2 10.8 22.5 12Q13.2 13.2 12 22.5Q10.8 13.2 1.5 12Q10.8 10.8 12 1.5Z"/></svg>'
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,700;1,6..96,500&family=Red+Hat+Display:wght@500;700;800&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#FCEFF3;color:#2A1420;font-family:"Red Hat Display",sans-serif;position:relative}}
.esq{{position:absolute;left:70px;top:54px;width:560px}}
.m{{width:290px}}
.k{{margin-top:30px;font:800 17px "Red Hat Display";letter-spacing:.2em;text-transform:uppercase;color:#B42A5B}}
h1{{font:700 54px/1.04 "Bodoni Moda",serif;color:#7A1F45;margin-top:14px;letter-spacing:-.01em}}
h1 em{{font-style:italic;font-weight:500;color:#B42A5B}}
.selos{{display:flex;gap:14px;margin-top:30px}}
.s{{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid #EDD2DB;border-radius:999px;padding:10px 20px 10px 12px;font:600 18px "Red Hat Display";color:#6C4858}}
.s i{{width:34px;height:34px;border-radius:50%;background:#7A1F45;color:#E8C06A;display:grid;place-items:center}}.s i svg{{width:19px;height:19px}}
.s b{{font-weight:800;color:#2A1420;font-size:20px}}
.arco{{position:absolute;overflow:hidden;border-radius:999px 999px 26px 26px;box-shadow:0 24px 50px -24px rgba(86,19,48,.6)}}
.arco img{{width:100%;height:100%;object-fit:cover}}
.a1{{width:330px;height:540px;right:60px;top:46px}}
.a2{{width:210px;height:300px;right:340px;top:290px;border:8px solid #FCEFF3}}
.b{{position:absolute;color:#C9993E}}.b svg{{width:100%;height:100%}}
.b1{{width:46px;height:46px;right:420px;top:200px}}.b2{{width:28px;height:28px;right:34px;top:560px;color:#E0507F}}
</style></head><body>
<div class="esq">
 <div class="m">{MARCA}</div>
 <p class="k">Nail bar · Earlsfort Terrace, Dublin 2</p>
 <h1>Nail art, BIAB and <em>wedding nails</em> by Louise</h1>
 <div class="selos">
  <div class="s"><i>{ESTR}</i><span><b>4.9</b> Google</span></div>
  <div class="s"><i>{ESTR}</i><span><b>5.0</b> Treatwell</span></div>
 </div>
</div>
<div class="arco a1"><img src="{IMG}/cerejas.jpg"></div>
<div class="arco a2"><img src="{IMG}/estrelas-vinho.jpg" style="object-position:30% 50%"></div>
<span class="b b1">{BRILHO}</span><span class="b b2">{BRILHO}</span>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=84); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
