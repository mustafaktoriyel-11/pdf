#!/usr/bin/env python3
"""Depo köküne yüklenen PDF'leri kataloğa ekler.

Kullanım (depo kökünde):  python3 araclar/ekle.py
- Kökteki her *.pdf için: ilk sayfadaki başlıktan sınav/ders/konu/tür çıkarılır,
  dosya dosya/<tyt|ayt|9..12>/<id>.pdf yoluna taşınır, kapak/<id>.webp üretilir,
  liste.json'a eklenir (aynı id varsa dosya ve sayfa bilgisi güncellenir; drive,
  takma gibi elle girilmiş alanlar korunur).
- Gerekenler: poppler-utils (pdfinfo, pdftotext, pdftoppm), Pillow.
"""
import json, os, re, subprocess, sys, unicodedata, datetime

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIRA = {
 'TYT': ['Temel Kavramlar 1','Temel Kavramlar 2','Sayı Basamakları','Bölme ve Bölünebilme','EBOB – EKOK',
         'Rasyonel Sayılar','Basit Eşitsizlikler','Mutlak Değer','Üslü İfadeler','Köklü İfadeler',
         'Çarpanlara Ayırma','Oran Orantı','Denklem Çözme','Sayı ve Kesir Problemleri','Yüzde, Kâr ve Zarar Problemleri','Yaş Problemleri','Hız ve Hareket Problemleri','Kümeler','Mantık','Fonksiyonlar 1','Fonksiyonlar 2',
         'Permütasyon','Kombinasyon','Olasılık','Veri ve İstatistik','Doğruda Açılar','Üçgende Açılar','Dik Üçgen ve Pisagor','Özel Üçgenler','Açıortay','Kenarortay','Üçgende Alan','Üçgende Benzerlik','Açı–Kenar Bağıntıları','Çokgenler','Dörtgenler','Dörtgenler 1','Dörtgenler 2','Dörtgenler 3','Çember ve Daire','Katı Cisimler','Analitik Geometri'],
 'AYT': ['Fonksiyonlar 1','Fonksiyonlar 2','İkinci Dereceden Denklemler','Eşitsizlikler','Parabol','Polinomlar',
         'Trigonometri 1: Temel Kavramlar','Trigonometri 2: Fonksiyonlar ve Üçgende Trigonometri',
         'Trigonometri 3: Formüller ve Denklemler','Meraklısına Trigonometri','Üstel–Logaritmik 1','Üstel–Logaritmik 2',
         'Aritmetik Dizi','Geometrik Dizi','Sayma ve Olasılık','Limit','Süreklilik','Türev 1','Türev 2','Türev 3',
         'İntegral 1','İntegral 2','İntegral 3'],
 'LGS': ['Çarpanlar ve Katlar','Üslü İfadeler','Kareköklü İfadeler','Veri Analizi','Olasılık',
         'Cebirsel İfadeler ve Özdeşlikler','Doğrusal Denklemler','Eşitsizlikler','Üçgenler','Eşlik ve Benzerlik',
         'Dönüşüm Geometrisi','Geometrik Cisimler'],
 '7. Sınıf': ['Tam Sayılar ve Rasyonel Sayılar','Cisimler, Alan ve Hacim','İstatistiksel Araştırma','Yansıma, Orta Dikme, Açıortay',
              'Kenarortay, Açıortay, Yükseklik','Oran ve Doğru Orantı','Olasılık','Cebirsel Düşünme','Daire ve Dörtgen Alanları'],
 '5. Sınıf': ['Geometrik Şekiller','Doğal Sayılar','Çevre ve Alan','Kesirler ve Yüzde','İstatistiksel Araştırma',
              'Cebirsel Düşünme','Veriden Olasılığa'],
 '6. Sınıf': ['Çarpanlar ve Katlar','Deneysel Olasılık','Kesirler ve Ondalık Gösterim','İstatistiksel Araştırma',
              'Geometrik Şekiller','Cebirsel İfadeler ve Örüntüler','Alan ve Çemberin Uzunluğu'],
}
_m = os.path.join(KOK, 'kaynak', 'maarif-akis', 'k')
if os.path.isdir(_m):
    for _k in sorted((json.load(open(os.path.join(_m, f), encoding='utf-8')) for f in os.listdir(_m) if f.endswith('.json')), key=lambda x: x['sira']):
        SIRA.setdefault(f"{_k['g']}. Sınıf", []).append(_k['ad'])

YAZILI = r'(?:(\d+)\.\s*Dönem\s+)?(\d+)\.\s*Yazılı'

def cal(*a): return subprocess.run(a, capture_output=True, text=True, check=True).stdout

def slug(s):
    s = re.sub(r'[^\w]+', '-', s.replace('ı','i').replace('İ','i'))   # – gibi işaretler de ayırıcı olsun
    s = unicodedata.normalize('NFKD', s).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','-', s).strip('-')

def coz(yol):
    info = cal('pdfinfo', yol)
    sayfa = int(re.search(r'^Pages:\s+(\d+)', info, re.M).group(1))
    satir = [l.strip() for l in cal('pdftotext','-l','1',yol,'-').splitlines() if l.strip()]
    tum = ' '.join(satir)
    ust = next((l for l in satir if re.match(r'(TYT|AYT|\d+\.\s*Sınıf)\b', l)), satir[0])                                   # "TYT Matematik • Mutlak Değer"
    sol, _, konu = ust.partition('•'); sol, konu = sol.strip(), konu.strip()
    m = re.match(r'(TYT|AYT)\s+(.+)', sol)
    if os.path.basename(yol).startswith('lgs-'):        # ortaokul: "8. Sınıf Matematik • Konu"
        m = re.match(r'(LGS|\d+\.\s*Sınıf)\s+(.+)', sol)
        m = m and re.match(r'(LGS) (.+)', 'LGS ' + m.group(2))
    ort = re.match(r'([5-8])-sinif-.+-(konu-ozeti|yeni-nesil-test)\.pdf$', os.path.basename(yol))
    if ort and 'hazirlik' not in yol and '-yazili' not in yol:   # ortaokul konu paketi: sınav alanı "5. Sınıf", id dosya adından
        m = re.match(r'([5-8]\. Sınıf) (.+)', re.sub(r'\s+', ' ', sol))
    else: ort = None
    lise = re.match(r'(9|1[01])-sinif-.+-(konu-ozeti|test)\.pdf$', os.path.basename(yol))   # 9-11 Maarif konu paketi
    if lise and 'yazili' not in yol:
        m = re.match(r'((?:9|1[01])\. Sınıf) (.+)', re.sub(r'\s+', ' ', sol)); ort = lise
    d = {'sayfa': sayfa, 'boyut_kb': round(os.path.getsize(yol)/1024)}
    test = 'test' in os.path.basename(yol).lower()   # dosya adında Test/Testi geçiyorsa test, yoksa konu özeti
    if m:
        d.update(sinav=m.group(1), ders=m.group(2), unite=konu)
        aytm = d['sinav'] in ('AYT', 'TYT') and d['ders'] in ('Matematik', 'Geometri')   # AYT ve TYT testleri "<Konu> – Test"
        if 'Meraklısına' in konu: d.update(tur='Test', baslik=konu+(' – Test' if aytm else ''))
        else: d.update(tur='Test' if test else 'Konu özeti', baslik=konu+((' – Test' if aytm else ' – Yeni Nesil Test') if test else ' – Konu Özeti'))
        # alt başlık: "a • b • c" satırları (başlıktan sonra, açıklama paragrafından önce)
        alt = []
        for l in satir[2:8]:
            if '•' in l and not re.match(r'(TYT|AYT|\d+\.\s*Sınıf)\b', l): alt.append(l)
            elif alt: break
        d['bolumler'] = [x.strip() for x in ' '.join(alt).split('•') if x.strip()]
        d['id'] = slug(d['sinav']+'-'+konu+('-yeni-nesil-test' if test else '-konu-ozeti'))
        d['klasor'] = d['sinav'].lower()
        if ort: d['id'] = os.path.basename(yol)[:-4]; d['klasor'] = ort.group(1)
    else:
        s = re.match(r'(\d+)\.\s*Sınıf\s+(.+)', sol)
        # dönem ve yazılı no: ilk sayfadaki "[N. Dönem] M. Yazılıya Hazırlık" başlığından (dönem yoksa 1)
        y = next((re.search(YAZILI, l) for l in satir if re.search(YAZILI, l)), None)
        if not y: sys.exit(f"{os.path.basename(yol)}: ilk sayfada yazılı numarası bulunamadı")
        donem, yazili = int(y.group(1) or 1), int(y.group(2))
        d.update(sinif=int(s.group(1)), sinav='Yazılı', ders=s.group(2), unite=f"{donem}. Dönem {yazili}. Yazılı",
                 tur='Yazılı testi' if test else 'Konu özeti')
        sonek = 'hazirlik-testi' if test else 'konu-ozeti'
        if (donem, yazili) == (1, 1):      # mevcut kayıtların id ve başlığı değişmesin
            d['baslik'] = f"{d['sinif']}. Sınıf {d['ders']} – 1. Yazılıya Hazırlık " + ('Testi' if test else 'Konu Özeti')
            d['id'] = slug(f"{d['sinif']}-sinif-{d['ders']}-1-yazili-{sonek}")
        else:
            d['baslik'] = f"{d['sinif']}. Sınıf {d['ders']} – {donem}. Dönem {yazili}. Yazılıya Hazırlık " + ('Testi' if test else 'Konu Özeti')
            d['id'] = slug(f"{d['sinif']}-sinif-{d['ders']}-{donem}-donem-{yazili}-yazili-{sonek}")
        d['bolumler'] = []
        d['klasor'] = str(d['sinif'])
    q = re.search(r'(\d+)\s+sorudan', tum) or re.search(r'Sorular\s*1\s*[–-]\s*(\d+)', tum)
    if d['tur'] != 'Konu özeti' and q: d['soru'] = int(q.group(1))
    t = re.search(r'Süre:\s*(\d+)\s*dk', tum)
    if t and d['tur'] != 'Konu özeti': d['sure_dk'] = int(t.group(1))
    return d

def kapak(pdf, hedef):
    from PIL import Image
    on = hedef[:-5]
    subprocess.run(['pdftoppm','-f','1','-l','1','-r','60','-png','-singlefile',pdf,on], check=True)
    Image.open(on+'.png').convert('RGB').save(hedef, quality=80); os.remove(on+'.png')

def sirala(p):
    g = {'TYT':0,'AYT':1,'LGS':3,'8. Sınıf':4,'7. Sınıf':5,'6. Sınıf':6,'5. Sınıf':7,'9. Sınıf':2.1,'10. Sınıf':2.2,'11. Sınıf':2.3}.get(p['sinav'], 2)
    s = SIRA.get(p['sinav'], [])
    if p['unite'] in s: k = s.index(p['unite'])
    else:
        y = re.match(YAZILI, p['unite']) if p['sinav'] == 'Yazılı' else None   # sınıf, dönem, yazılı, ders
        k = p.get('sinif',0)*1000 + ((int(y.group(1))*10 + int(y.group(2))) * 10 if y else 0) + (1 if 'Temel' in p['ders'] else 0)
    return (g, k, 0 if p['tur']=='Konu özeti' else 1)

def main():
    lj = os.path.join(KOK,'liste.json'); L = json.load(open(lj, encoding='utf-8'))
    var = {p['id']: p for p in L['pdfler']}
    gelen = sorted(f for f in os.listdir(KOK) if f.lower().endswith('.pdf'))
    bugun = datetime.date.today().isoformat()
    yeni = []
    for f in gelen:
        d = coz(os.path.join(KOK,f)); klasor = d.pop('klasor')
        os.makedirs(os.path.join(KOK,'dosya',klasor), exist_ok=True); os.makedirs(os.path.join(KOK,'kapak'), exist_ok=True)
        d['dosya'] = f"dosya/{klasor}/{d['id']}.pdf"; d['kapak'] = f"kapak/{d['id']}.webp"
        os.replace(os.path.join(KOK,f), os.path.join(KOK,d['dosya']))
        kapak(os.path.join(KOK,d['dosya']), os.path.join(KOK,d['kapak']))
        eski = var.get(d['id'], {})
        for k in ('drive','takma','ilgili'):
            if k in eski: d[k] = eski[k]
        if not d.get('bolumler') and eski.get('bolumler'): d['bolumler'] = eski['bolumler']   # yazılılarda elle girilen konular
        d['eklenme'] = eski.get('eklenme', bugun)
        d['guncelleme'] = bugun
        if 'yazi' in eski: d['yazi'] = eski['yazi']
        var[d['id']] = d; yeni.append(d['id']); print('+', d['id'], '<-', f)
    # konu özeti <-> test eşleşmesi
    for p in var.values():
        if 'ilgili' in p: continue
        es = [q for q in var.values() if q is not p and q['sinav']==p['sinav'] and q['unite']==p['unite']
              and q.get('sinif')==p.get('sinif') and q['ders']==p['ders'] and q['tur']!=p['tur']]
        if len(es)==1: p['ilgili'] = es[0]['id']
    L['pdfler'] = sorted(var.values(), key=sirala)
    open(lj,'w',encoding='utf-8').write(json.dumps(L, ensure_ascii=False, indent=1)+'\n')
    print(len(gelen), 'PDF eklendi; katalogda', len(L['pdfler']), 'PDF')
    import etiketle; etiketle.main(yeni)            # PDF iç bilgileri: başlık, yazar, anahtar kelimeler
    import sayfalar; sayfalar.main()

if __name__ == '__main__': main()
