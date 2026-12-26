"""Sohbet E (AYT Geometri) özetlerinin ortak yerleşimi: eski şekiller + yeni düzen (sayfa başına bir konu)."""
import os, re, sys
_K = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_K, '..', 'ortak'))
import ozet_yeni as Y
from ayt_ozet import YOK, VAR


def H1(t, s, y):
    bas, _, soru = t.partition(': ')
    ara_, _, son = y.rpartition('<br>')
    return (f'<div class="h"><b class="et">{bas}</b><p>{soru}</p><div class="sk">{s}</div>'
            f'<div class="y">{f"<div>{ara_}</div>" if ara_ else ""}<div class="cv">{son}</div></div></div>')


def ht(*a):
    return ''


def kutu(no, ad, ust, hucre, cls=''):
    return (ad, ust, hucre)


def hata2(*satir):
    """(durum, nedeni, yanlış, doğru) satırları."""
    h = ''.join(Y.sik_hata(*s) for s in satir)
    return h.replace('Sık hata</b>', 'Sık hata</b>', 1)


def denemeler(soru_cevap, sekil):
    """ozet_yeni.denemeler gibi; sekil = {soru no: svg} olanlarda şekil işlem alanının sağında durur."""
    h = Y.denemeler(*soru_cevap)
    kutular = h.split('İşlem alanın</span>')
    assert len(kutular) == 4
    out = kutular[0]
    for i in (1, 2, 3):
        out += 'İşlem alanın</span>'
        if i in sekil:
            out += f'<div class="ds">{sekil[i]}</div>'
        out += kutular[i]
    return out


def bitir(klasor, pid, konu, altlar, konular, ekler, ek_css='', sekiller={}):
    """konular: kutu() çıktıları; ekler: her konu için (kural, neden, denemeler, hatalar)."""
    assert len(konular) == len(ekler)
    kutular = []
    for i, ((ad, ust, hucre), (kural, ned, dene, hatalar)) in enumerate(zip(konular, ekler), 1):
        kutular.append(
            f'<div class="kutu"><div class="bas">{i}. {ad}</div><div class="ic">'
            f'<div class="ust-k"><div class="kural">{kural}</div><div class="eski">{ust}</div>{Y.neden(ned)}</div>'
            f'<div class="iki">{hucre}</div>{denemeler(dene, {q: s for (k, q), s in sekiller.items() if k == i})}{hata2(*hatalar)}</div></div>')
    Y.yaz_ozet(klasor, pid, konu, altlar, kutular, sinav='AYT', geometri=True)
    yol = os.path.join(klasor, 'konu-ozeti.html')
    h = open(yol, encoding='utf-8').read()
    h = re.sub(r'(?<=[";])color:#1e3fd8', 'color:var(--lacivert)', h)
    css = ('.eski{align-self:stretch;font-size:13px}.eski svg{display:block;margin:0 auto}'
           '.ust1{display:flex;align-items:center;justify-content:center;gap:10px}.ust1 .f{flex:none}.ust1 .k{flex:1;text-align:center}'
           '.k .b{font-size:15.5px;font-weight:700;color:var(--lacivert);line-height:21px;margin-bottom:5px}'
           '.k .o{font-size:14.5px;font-weight:700;line-height:21px}.k .n{font-size:12px;line-height:16px;margin-top:6px}'
           '.dizi{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr)}.dz{text-align:center;display:flex;flex-direction:column}.dz+.dz{border-left:1px solid var(--kenar)}'
           '.dt{color:var(--lacivert);font-size:12.5px}.dz svg{margin:auto}.df{font-size:12.5px;font-weight:700;white-space:nowrap}'
           '.dn{text-align:center;font-size:12px;padding-top:5px}.kck{font-size:11.5px}'
           '.h{align-items:stretch;text-align:center}.h .et{text-align:left}.h p{font-weight:700;margin:0 0 3px}.h .sk{margin:auto 0;font-size:12px}'
           '.h .sk svg{display:block;margin:0 auto}.h .y{margin-top:4px;font-size:13px;line-height:18px}'
           'div:has(>.ds){flex:1 0 auto!important;min-height:auto!important}.ds{align-self:flex-end;margin:-14px 14px 2px 0}.ds svg{display:block;width:auto;height:auto;max-height:96px}.sayfa:first-child .h .sk svg{max-height:100px;width:auto;height:auto}.sayfa:first-child .eski svg{max-height:104px;width:auto;height:auto}.sayfa:first-child .ds svg{max-height:72px}.ikili svg{max-height:118px;width:auto;height:auto}'
           '.hata+.hata{border-top:1px dashed #efc4c4}') + ek_css
    h = h.replace('</style>', css + '</style>', 1)
    open(yol, 'w', encoding='utf-8').write(h)
