"""Yeni düzen konu özeti (sayfa başına bir konu) ortak parçaları. Pilot: kaynak/ozet-pilot-oran/uret.py
Bu dosyayı paralel çalışan sohbetler DEĞİŞTİRMEZ; konuya özel kod kendi uret.py dosyasında kalır."""
from sinir import metin as sinir_metin
import os, re
from ayt_ozet import *

M, SOLUK = '#1e3fd8', '#5a628f'
SVG_GEOMETRI = {'#1e3fd8': '#d2752f', '#0b1a7a': '#b85a1c', '#dfe5ff': '#fde6cf', '#eef1ff': '#fef3e6'}


def neden(metin):
    return f'<div class="kural" style="font-size:13px;font-weight:400;color:#222"><b style="color:var(--mavi)">Neden?</b> {metin}</div>'


def denemeler(*soru_cevap):
    """Üç (soru, cevap): cevap sağda ters yazılı, altında noktalı işlem alanı."""
    assert len(soru_cevap) == 3
    return ''.join(
        f'<div style="display:flex;align-items:center;gap:10px;padding:4px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
        f'<b style="color:var(--mavi)">Sen dene {i}</b><span style="flex:1">{soru}</span>'
        f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK}">Cevap: {cevap}</span></div>'
        f'<div style="flex:1;min-height:36px;display:flex;flex-direction:column;margin:0 12px 7px;border:1px dashed var(--kenar);border-radius:10px;'
        f'background:#fff radial-gradient(#c3c8dc 1px,transparent 1.2px) 0 0/18px 18px">'
        f'<span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>'
        for i, (soru, cevap) in enumerate(soru_cevap, 1))


def sik_hata(durum, nedeni, yanlis, dogru):
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#7a3b3b">{nedeni}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>')


def yaz_ozet(klasor, pid, konu, altlar, kutular, sinav='TYT', geometri=False):
    """kutular: kutu HTML'leri; her biri ayrı sayfa. konu-ozeti.html yazar."""
    ders = f"{sinav} {'Geometri' if geometri else 'Matematik'}"
    bolum = konu.replace('i', 'İ').replace('ı', 'I').upper()
    yaz(klasor, pid, konu, f'{konu} – Konu Özeti', altlar, '', bolum, [[k] for k in kutular], sinav=sinav, ders=ders)
    if geometri:
        yol = os.path.join(klasor, 'konu-ozeti.html')
        h = open(yol, encoding='utf-8').read()

        def boya(m):
            s = m.group(0)
            for eski, yeni in SVG_GEOMETRI.items():
                s = s.replace(eski, yeni)
            return s
        h = re.sub(r'<svg.*?</svg>', boya, h, flags=re.S)
        h = h.replace('</style></head>', '</style><link rel="stylesheet" href="../geometri.css"><meta name="tema" content="turuncu"></head>')
        open(yol, 'w', encoding='utf-8').write(sinir_metin(h))
