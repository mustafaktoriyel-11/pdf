"""Sınırlı integral, toplam ve çarpım işareti: üst sınır işaretin tam üstünde, alt sınır tam altında (Mustafa istedi, 28.12.2026).
ust_alt('∫', a, b) -> a altta, b üstte. metin(h): '∫₀⁴' gibi yazılmış sınırları aynı biçime çevirir."""
import re, functools
BOY = {'∫': 1.75, '∑': 1.3, 'Σ': 1.3, '∏': 1.3}


@functools.lru_cache(None)
def _yol(i):
    from fontTools.ttLib import TTFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.boundsPen import BoundsPen
    import subprocess
    f = TTFont(subprocess.check_output(['fc-match', '-f', '%{file}', 'DejaVu Serif']).decode()); g = f.getGlyphSet(); a = f.getBestCmap()[ord(i)]
    p = SVGPathPen(g, lambda v: str(round(v))); g[a].draw(p); b = BoundsPen(g); g[a].draw(b); x0, y0, x1, y1 = b.bounds; e = f['head'].unitsPerEm
    return p.getCommands(), x0, y1, x1 - x0, y1 - y0, e


def ust_alt(i, a, b):
    k = BOY[i]; a, b = (re.sub(r'^-', '−', str(v)) for v in (a, b))
    d, x0, y1, w, h, e = _yol(i); H = k * h / e      # çizim: her cihazda ve PDF'te sınırlarla arası hep aynı kalır
    s = (f'<svg role="img" aria-label="{"integral" if i == "∫" else "çarpım" if i == "∏" else "toplam"}" viewBox="{x0:g} {-y1:g} {w:g} {h:g}" '
         f'style="display:block;width:{H * w / h:.2f}em;height:{H:.2f}em;margin:.1em 0;flex:none"><path transform="scale(1,-1)" fill="currentColor" d="{d}"/></svg>')
    y = '<span style="font-size:.64em;line-height:1.05;font-style:normal;white-space:nowrap">%s</span>'
    return ('<span class="ustalt" style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1;margin:1px .16em 1px .06em">'
            + y % b + s + y % a + '</span>')


_A = dict(zip('₀₁₂₃₄₅₆₇₈₉₋ₐₓ', '0123456789−ax')); _U = dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁻ᵃᵇᶜᵏⁿˣ', '0123456789−abcknx')); _A['ᵦ'] = 'b'


def metin(h):
    c = lambda m: ust_alt('∫', ''.join(_A[z] for z in m[1]), ''.join(_U[z] for z in m[2]))
    return re.sub('∫([%s]+)([%s]+)' % (''.join(_A), ''.join(_U)), c, h)


def sinirli(i, a, b): return ust_alt(i, a, b)
