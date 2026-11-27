"""Marca do Elite Nail Bar em vetor.

O salão não tem logo: a foto do perfil do Instagram é a própria sala (paredes rosa, móveis brancos,
divã rosa-choque). A marca d'água que a Louise põe nas fotos é "@elite_nailbar" num serifado grosso.
Por isso a marca aqui é só um letreiro limpo, nas cores da sala, sem rebrand:
  - "Elite" em Bodoni Moda 700 (serifado de alto contraste, parecido com a marca d'água das fotos);
  - o pingo do "i" virou uma unha amendoada (o formato que mais aparece no trabalho dela);
  - "NAIL BAR" em Red Hat Display 800, espaçado.
As letras viram curvas (path) a partir das fontes em fontes-logo/ (OFL, Google Fonts).
"""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTES = pathlib.Path(__file__).resolve().parent / "fontes-logo"
_cache = {}
BERRY = "#7A1F45"
ROSA = "#E0507F"


def _fonte(nome):
    if nome not in _cache:
        _cache[nome] = TTFont(str(FONTES / nome))
    return _cache[nome]


def texto(fonte, s, x, base, tam, esp=0.0):
    f = _fonte(fonte); gs = f.getGlyphSet(); cmap = f.getBestCmap(); k = tam / f["head"].unitsPerEm
    pen = SVGPathPen(gs); cx = x
    for ch in s:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, cx, base)))
        cx += gs[g].width * k + esp
    return pen.getCommands(), cx


def largura(fonte, s, tam, esp=0.0):
    return texto(fonte, s, 0, 0, tam, esp)[1] - esp


def unha(cx, cy, w, h):
    """Unha amendoada em pé: base reta arredondada embaixo, ponta fina em cima."""
    l, r, t, b = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    return ("M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1f"
            "C%.1f %.1f %.1f %.1f %.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1fZ") % (
        cx, t,
        cx + w * .32, t + h * .1, r, t + h * .42, r, b - h * .28,
        r, b - h * .05, cx + w * .26, b, cx, b,
        cx - w * .26, b, l, b - h * .05, l, b - h * .28,
        l, t + h * .42, cx - w * .32, t + h * .1, cx, t)


# medidas do letreiro (unidades do viewBox)
_T = 120            # corpo de "Elite"
_BASE = 128         # linha de base de "Elite"
_T2 = 25            # corpo de "NAIL BAR"
_ESP2 = 9.5


def _partes():
    k = _T / 2000
    d1, x = texto("bodoni-700.woff", "El", 0, _BASE, _T)
    xi = x
    d2, x = texto("bodoni-700.woff", "ıte", x, _BASE, _T)
    w = x
    # pingo do i: unha centrada no fuste do i (52..592 no desenho da letra)
    cx = xi + (52 + 592) / 2 * k
    pingo = unha(cx, _BASE - 1380 * k, 22, 34)
    return d1 + d2, pingo, w


def svg(cor=BERRY, acento=ROSA, classe="", rotulo="Elite Nail Bar", sub=True):
    letras, pingo, w = _partes()
    pad = 6
    W = w + pad * 2
    corpo = ['<path d="%s" fill="%s"/>' % (letras, cor), '<path d="%s" fill="%s"/>' % (pingo, acento)]
    H = _BASE + 16
    if sub:
        lw = largura("redhat-800.woff", "NAIL BAR", _T2, _ESP2)
        x0 = (w - lw) / 2
        b2 = _BASE + 52
        d3, _ = texto("redhat-800.woff", "NAIL BAR", x0, b2, _T2, _ESP2)
        corpo.append('<path d="%s" fill="%s"/>' % (d3, cor))
        y = b2 - _T2 * .36
        corpo.append('<path d="M2 %.1fH%.1fM%.1f %.1fH%.1f" stroke="%s" stroke-width="2.4"/>' % (y, x0 - 16, x0 + lw + 16, y, w - 2, acento))
        H = b2 + 10
    a11y = ('role="img" aria-label="%s"' % rotulo) if rotulo else 'aria-hidden="true"'
    cl = (' class="%s"' % classe) if classe else ""
    return '<svg viewBox="%.0f 0 %.0f %.0f"%s %s><g>%s</g></svg>' % (-pad, W, H, cl, a11y, "".join(corpo))


def favicon():
    """Unha amendoada rosa com o E em branco."""
    d, x = texto("bodoni-700.woff", "E", 0, 0, 40)
    k = 40 / 2000
    ox = 32 - (33 + 1194) / 2 * k
    dE, _ = texto("bodoni-700.woff", "E", ox, 32 + 750 * k + 3, 40)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
            '<path d="%s" fill="%s"/><path d="%s" fill="#fff"/></svg>') % (unha(32, 32, 46, 62), BERRY, dE)


if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parent / "logo-teste.html"
    out.write_text('<body style="background:#FCEFF3;padding:40px">' + svg().replace("<svg ", '<svg style="width:520px" ', 1)
                   + '<div style="background:#7A1F45;padding:30px;width:520px;margin-top:20px">' + svg(cor="#fff", acento="#F6B5C8").replace("<svg ", '<svg style="width:460px" ', 1) + "</div>"
                   + favicon().replace("<svg ", '<svg style="width:128px;margin-top:20px" ', 1) + "</body>")
    print(out)
