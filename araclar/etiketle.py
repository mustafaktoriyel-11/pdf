#!/usr/bin/env python3
"""PDF dosyalarının iç bilgilerini (başlık, yazar, konu, anahtar kelimeler) liste.json'dan yazar.
Google PDF sonuçlarında dosyanın iç başlığını gösterir; Chromium çıktısında bu "Test" gibi kalıyordu.

Kullanım (depo kökünde):  python3 araclar/etiketle.py ID [ID ...]     |   python3 araclar/etiketle.py --hepsi
Gerekenler: pypdf.  ekle.py yeni eklenen PDF'ler için bunu kendiliğinden çağırır.
"""
import json, os, sys
from pypdf import PdfReader, PdfWriter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sayfalar

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def etiketle(p):
    yol = os.path.join(KOK, p['dosya'])
    baslik = p['baslik'] if p.get('sinif') else f"{p['sinav']} {p['baslik']}"
    if p.get('sinif'): baslik += f" ({sayfalar.ogretim_yili(p)})"
    anahtar = [p.get('sinav', ''), p['ders'], p['tur']] + p.get('bolumler', [])
    if p.get('sinif'):
        y = sayfalar.yazili_adi(p)
        anahtar = [f"{p['sinif']}. sınıf {p['ders'].lower()} {y}", f"{y}ya hazırlık", sayfalar.ogretim_yili(p)] + anahtar
    w = PdfWriter(clone_from=PdfReader(yol))
    w.add_metadata({'/Title': baslik, '/Author': 'Mustafa Gökdemir (MustaFaktoriyel)', '/Subject': sayfalar.aciklama(p),
                    '/Keywords': ', '.join(k for k in anahtar if k), '/Creator': 'MustaFaktoriyel – pdf.mustafaktoriyel.com'})
    gecici = yol + '.tmp'
    with open(gecici, 'wb') as f: w.write(f)
    os.replace(gecici, yol)

def main(ids):
    L = json.load(open(os.path.join(KOK, 'liste.json'), encoding='utf-8'))['pdfler']
    hepsi = ids == ['--hepsi']
    for p in L:
        if hepsi or p['id'] in ids:
            etiketle(p); print('etiket:', p['id'])

if __name__ == '__main__': main(sys.argv[1:])
