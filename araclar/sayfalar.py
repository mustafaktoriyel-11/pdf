#!/usr/bin/env python3
"""liste.json'dan her PDF için arama motoruna uygun tanıtım sayfası (k/<id>/index.html),
sitemap.xml ve robots.txt üretir. ekle.py sonunda kendiliğinden çağrılır; elle de çalışır:
    python3 araclar/sayfalar.py
"""
import json, os, shutil, html, datetime, glob, re

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://pdf.mustafaktoriyel.com/'
BLOG = 'https://www.mustafaktoriyel.com'
GRUP = {'Meraklısına': 'Meraklısına', 'TYT': 'TYT', 'AYT': 'AYT', 'Yazılı': 'Yazılıya hazırlık', 'LGS': 'Ortaokul · LGS', '5. Sınıf': '5. Sınıf Matematik', '6. Sınıf': '6. Sınıf Matematik', '7. Sınıf': '7. Sınıf Matematik', '9. Sınıf': '9. Sınıf Matematik', '10. Sınıf': '10. Sınıf Matematik', '11. Sınıf': '11. Sınıf Matematik'}
ORTA = ('LGS', '5. Sınıf', '6. Sınıf', '7. Sınıf', '8. Sınıf')     # ortaokul: liseyle karışmaz
KONU = ('TYT', 'AYT', '9. Sınıf', '10. Sınıf', '11. Sınıf') + ORTA
e = lambda s: html.escape(str(s), quote=True)

def etiket(p):
    return ' · '.join([f"{p['sinif']}. Sınıf", p['ders']] if p.get('sinif') else [p['sinav'], p['ders']])

def ogretim_yili(p):
    y, a = int(p['eklenme'][:4]), int(p['eklenme'][5:7])
    return f"{y}–{y+1}" if a >= 8 else f"{y-1}–{y}"

def yazili_adi(p):                                   # "1. Dönem 2. Yazılı" -> "1. dönem 2. yazılı"
    return p['unite'].replace('Dönem', 'dönem').replace('Yazılı', 'yazılı')

def aciklama(p):
    ne = {'Konu özeti': 'konu özeti', 'Test': 'yeni nesil test', 'Yazılı testi': 'yazılıya hazırlık testi'}.get(p['tur'], p['tur'].lower())
    if p.get('sinav') in ('AYT', 'TYT', 'Meraklısına') and p['tur'] == 'Test' and p['baslik'].endswith(' – Test'): ne = 'test'
    bas = (f"{p['sinif']}. sınıf {p['ders']} {yazili_adi(p)}ya hazırlık {'testi' if p['tur'] == 'Yazılı testi' else ne}, {ogretim_yili(p)}" if p.get('sinif')
           else f"{p['sinav']} {p['ders']} {p['unite']} {ne}")
    ek = []
    if p.get('soru'): ek.append(f"{p['soru']} soru" + (f", {p['sure_dk']} dakika" if p.get('sure_dk') else ''))
    ek.append(f"{p['sayfa']} sayfa PDF")
    s = bas[0].upper() + bas[1:] + ' (' + ', '.join(ek) + ').'
    if p.get('bolumler'): s += ' Konular: ' + ', '.join(p['bolumler'][:6]) + '.'
    return s + ' Ücretsiz oku ya da indir.'

TR = str.maketrans('çğıöşüÇĞİÖŞÜ', 'cgiosuCGIOSU')
def sinav_kim(p):                                    # 9-sinif-matematik-1-donem-2-yazili
    if not p.get('sinif'): return None
    import re
    m = re.match(r'(\d+)\. Dönem (\d+)\. Yazılı', p.get('unite', ''))
    if not m: return None
    ders = p['ders'].translate(TR).lower().replace(' ', '-')
    return f"{p['sinif']}-sinif-{ders}-{m.group(1)}-donem-{m.group(2)}-yazili"

def sinavlar(L):                                     # {kim: [konu özeti, test]}
    S = {}
    for q in L:
        k = sinav_kim(q)
        if k: S.setdefault(k, []).append(q)
    for v in S.values(): v.sort(key=lambda q: q['tur'] != 'Konu özeti')
    return S

def kanonik(p, url):
    """Tanıtım sayfasının kanonik adresi: konu yazısı varsa blogdaki yazı (asıl içerik orada,
    PDF yazıya gömülü). Böylece ince tanıtım sayfası yazıyla yarışmaz; Google sinyali yazıda toplar."""
    return BLOG + p['yazi'] if p.get('yazi') else url

def sinav_adi(p):
    return f"{p['sinif']}. Sınıf {p['ders']} {p['unite']}ya Hazırlık"

IK_AC = '<svg class="ikon" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>'
IK_IN = '<svg class="ikon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>'

def sayfa(p, L):
    by = {q['id']: q for q in L}
    url = f"{SITE}k/{p['id']}/"
    kan = kanonik(p, url)
    baslik = p['baslik'] if not p.get('sinav') in KONU else f"{p['sinav']} {p['baslik']}"
    if p.get('tur') == 'Deneme': baslik = p['baslik']      # başlıkta sınav adı zaten var
    sbaslik = f"{baslik} ({ogretim_yili(p)})" if p.get('sinif') else baslik      # <title>/og:title
    il = by.get(p.get('ilgili'))
    grup = [q for q in L if q['sinav'] == p['sinav'] and q['id'] != p['id']]
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": baslik, "description": aciklama(p),
          "url": url, "inLanguage": "tr", "learningResourceType": p['tur'], "educationalLevel": GRUP.get(p['sinav'], p['sinav']),
          "about": p['unite'] if p.get('sinav') in KONU else p['ders'], "isAccessibleForFree": True,
          "image": SITE + p['kapak'], "encoding": {"@type": "MediaObject", "contentUrl": SITE + p['dosya'], "encodingFormat": "application/pdf"},
          "author": {"@type": "Person", "@id": BLOG + "/#mustafa", "name": "Mustafa Gökdemir", "url": BLOG + "/"},
          "publisher": {"@type": "Organization", "@id": BLOG + "/#org", "name": "MustaFaktoriyel"}}
    if p.get('soru'): ld["numberOfQuestions"] = p['soru']
    if p.get('bolumler'): ld["teaches"] = p['bolumler']
    ld["datePublished"] = p['eklenme']; ld["dateModified"] = p.get('guncelleme', p['eklenme'])
    if p.get('sinif'):
        ld["educationalLevel"] = f"{p['sinif']}. sınıf"
        ld["keywords"] = ', '.join([f"{p['sinif']}. sınıf {p['ders'].lower()} {yazili_adi(p)}", f"{p['sinif']}. sınıf {p['ders'].lower()} {yazili_adi(p)} soruları",
                                    f"{p['sinif']}. sınıf {p['ders'].lower()} {yazili_adi(p)} pdf", f"{yazili_adi(p)}ya hazırlık", ogretim_yili(p)] + p.get('bolumler', []))
    if p.get('sure_dk'): ld["timeRequired"] = f"PT{p['sure_dk']}M"
    yol = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Konu PDF'leri", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": GRUP.get(p['sinav'], p['sinav']), "item": SITE + '?s=' + p['sinav']},
        {"@type": "ListItem", "position": 3, "name": p['baslik'], "item": url}]}
    bol = ''.join(f'<li>{e(b)}</li>' for b in p.get('bolumler', []))
    sinif_ = ' class="mf-lgs"' if p['sinav'] in ORTA else ' class="mf-mm"' if p['sinav'] == 'Meraklısına' else ''
    css_ = '?v=271226n' if sinif_ else ''
    kok = '../../?s=LGS' if p['sinav'] in ORTA else '../../?s=Meraklısına' if p['sinav'] == 'Meraklısına' else '../../'
    bilgi = [e(p['tur'])] + ([f"{p['soru']} soru"] if p.get('soru') else []) + ([f"{p['sure_dk']} dk"] if p.get('sure_dk') else []) + [f"{p['sayfa']} sayfa"]
    diger = ''.join(f'<li><a href="../{e(q["id"])}/">{e(q["baslik"])}</a></li>' for q in grup)
    return f'''<!DOCTYPE html>
<html lang="tr"{sinif_}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(sbaslik)} PDF | MustaFaktoriyel</title>
<meta name="description" content="{e(aciklama(p))}">
<link rel="canonical" href="{e(kan)}">
<meta property="og:type" content="article">
<meta property="og:title" content="{e(sbaslik)} PDF">
<meta property="og:description" content="{e(aciklama(p))}">
<meta property="og:image" content="{SITE}{e(p['kapak'])}">
<meta property="og:url" content="{e(kan)}">
<meta property="og:locale" content="tr_TR">
<meta name="theme-color" content="#141B3F">
<link rel="icon" href="../../apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700;900&display=swap">
<link rel="stylesheet" href="../../css/site.css{css_}">
<script>try{{var t=localStorage.getItem('mf-tema');if(t==='gece'||t==='dark')document.documentElement.classList.add('mf-gece');}}catch(e){{}}</script>
<script type="application/ld+json">{json.dumps([ld, yol], ensure_ascii=False)}</script>
</head>
<body>
<header class="ust"><div class="ust-ic">
  <a class="logo" href="{BLOG}" aria-label="MustaFaktoriyel ana site"><span class="logo-k" aria-hidden="true">M<b>!</b></span><span class="logo-y">MustaFaktoriyel</span></a>
  <button type="button" class="dgm dgm-ust" id="tema"></button>
</div></header>
<main class="kap tanit">
  <nav class="yol" aria-label="Konum"><a href="{kok}">Konu PDF'leri</a> <span aria-hidden="true">›</span> <a href="../../?s={e(p['sinav'])}">{e(GRUP.get(p['sinav'], p['sinav']))}</a></nav>
  <div class="tanit-ust">
    <a class="tanit-kapak" href="../../g/?d={e(p['id'])}"><img src="../../{e(p['kapak'])}" alt="{e(p['baslik'])} ilk sayfa" width="497" height="702"></a>
    <div class="tanit-bilgi">
      <span class="kart-t">{e(p['tur'])}</span>
      <h1>{e(p['baslik'])}</h1>
      <p class="alt">{e(etiket(p))}</p>
      <p class="tanit-m">{' · '.join(bilgi[1:])}</p>
      <div class="tanit-dg">
        <a class="dgm dgm-t" href="../../g/?d={e(p['id'])}">{IK_AC}Tarayıcıda aç</a>
        <a class="dgm dgm-c" href="../../{e(p['dosya'])}" download>{IK_IN}İndir</a>
      </div>
      {f'<p class="tanit-il"><a href="../{e(il["id"])}/">{"Bu konunun özeti" if il["tur"]=="Konu özeti" else "Bu konunun testi"}: {e(il["baslik"])} →</a></p>' if il else ''}
      {f'<p class="tanit-il"><a href="../{sinav_kim(p)}/">Bu sınavın tüm dosyaları (konu özeti + test) →</a></p>' if sinav_kim(p) else ''}
      {f'<p class="tanit-il"><a href="{BLOG}{e(p["yazi"])}">{"Optik form ve çözümler" if p.get("tur")=="Deneme" else "Konu yazısını sitede oku"} →</a></p>' if p.get('yazi') else ''}
    </div>
  </div>
  {f'<section class="tanit-bol"><h2>Bu PDF&#39;te neler var?</h2><ul>{bol}</ul></section>' if bol else ''}
  <section class="tanit-diger"><h2>Diğer {e(GRUP.get(p['sinav'], p['sinav']))} PDF&#39;leri</h2><ul>{diger}</ul></section>
</main>
<footer class="alt-bilgi"><div>
  <a href="{kok}">Tüm PDF'ler</a>
  <a href="{BLOG}">Ana site</a>
  <a href="{BLOG}/p/gizlilik-politikasi.html">Gizlilik politikası</a>
</div></footer>
<script src="../../js/tema.js"></script>
<script>mfTemaDugme(document.getElementById('tema'));</script>
</body>
</html>
'''

def sinav_sayfa(kim, P, S):
    p = P[0]; url = f"{SITE}k/{kim}/"; ad = sinav_adi(p); yil = ogretim_yili(p)
    kan = next((BLOG + q['yazi'] for q in P if q.get('yazi')), url)
    bol = []
    for q in P:
        for b in q.get('bolumler', []):
            if b not in bol: bol.append(b)
    ac = (f"{p['sinif']}. sınıf {p['ders']} {yazili_adi(p)}ya hazırlık: konu özeti ve hazırlık testi tek sayfada, {yil}. "
          + (f"Konular: {', '.join(bol[:6])}. " if bol else '') + "Ücretsiz oku ya da indir.")
    ayni = sorted([k for k in S if k != kim and S[k][0]['sinif'] == p['sinif'] and S[k][0]['ders'] == p['ders']])
    diger = sorted([k for k in S if k != kim and k not in ayni], key=lambda k: (S[k][0]['sinif'], k))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": ad, "description": ac, "url": url, "inLanguage": "tr",
          "educationalLevel": f"{p['sinif']}. sınıf", "isAccessibleForFree": True,
          "author": {"@type": "Person", "@id": BLOG + "/#mustafa", "name": "Mustafa Gökdemir", "url": BLOG + "/"},
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}k/{q['id']}/", "name": q['baslik']} for i, q in enumerate(P)]}}
    if bol: ld["about"] = bol
    yol = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Konu PDF'leri", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Yazılıya hazırlık", "item": SITE + '?s=Yazılı'},
        {"@type": "ListItem", "position": 3, "name": ad, "item": url}]}
    kartlar = ''
    for q in P:
        bilgi = ([f"{q['soru']} soru"] if q.get('soru') else []) + ([f"{q['sure_dk']} dk"] if q.get('sure_dk') else []) + [f"{q['sayfa']} sayfa"]
        kartlar += f'''<div class="tanit-ust">
    <a class="tanit-kapak" href="../../g/?d={e(q['id'])}"><img src="../../{e(q['kapak'])}" alt="{e(q['baslik'])} ilk sayfa" width="497" height="702" loading="lazy"></a>
    <div class="tanit-bilgi">
      <span class="kart-t">{e(q['tur'])}</span>
      <h2 class="sinav-b"><a href="../{e(q['id'])}/">{e(q['baslik'])}</a></h2>
      <p class="tanit-m">{' · '.join(bilgi)}</p>
      <div class="tanit-dg">
        <a class="dgm dgm-t" href="../../g/?d={e(q['id'])}">{IK_AC}Tarayıcıda aç</a>
        <a class="dgm dgm-c" href="../../{e(q['dosya'])}" download>{IK_IN}İndir</a>
      </div>
    </div>
  </div>
  '''
    li = lambda ks: ''.join(f'<li><a href="../{k}/">{e(sinav_adi(S[k][0]))}</a></li>' for k in ks)
    bolh = ''.join(f'<li>{e(b)}</li>' for b in bol)
    yazi = next((q['yazi'] for q in P if q.get('yazi')), None)
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(ad)} ({yil}) Konu Özeti ve Test PDF | MustaFaktoriyel</title>
<meta name="description" content="{e(ac)}">
<link rel="canonical" href="{e(kan)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(ad)} ({yil}) Konu Özeti ve Test PDF">
<meta property="og:description" content="{e(ac)}">
<meta property="og:image" content="{SITE}{e(p['kapak'])}">
<meta property="og:url" content="{e(kan)}">
<meta property="og:locale" content="tr_TR">
<meta name="theme-color" content="#141B3F">
<link rel="icon" href="../../apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700;900&display=swap">
<link rel="stylesheet" href="../../css/site.css">
<script>try{{var t=localStorage.getItem('mf-tema');if(t==='gece'||t==='dark')document.documentElement.classList.add('mf-gece');}}catch(e){{}}</script>
<script type="application/ld+json">{json.dumps([ld, yol], ensure_ascii=False)}</script>
</head>
<body>
<header class="ust"><div class="ust-ic">
  <a class="logo" href="{BLOG}" aria-label="MustaFaktoriyel ana site"><span class="logo-k" aria-hidden="true">M<b>!</b></span><span class="logo-y">MustaFaktoriyel</span></a>
  <button type="button" class="dgm dgm-ust" id="tema"></button>
</div></header>
<main class="kap tanit">
  <nav class="yol" aria-label="Konum"><a href="../../">Konu PDF'leri</a> <span aria-hidden="true">›</span> <a href="../../?s=Yazılı">Yazılıya hazırlık</a></nav>
  <h1 class="sinav-h">{e(ad)}</h1>
  <p class="alt">{p['sinif']}. Sınıf · {e(p['ders'])} · {yil} · Konu özeti ve hazırlık testi</p>
  <div class="sinav-k">
  {kartlar}</div>
  {f'<section class="tanit-bol"><h2>Sınav konuları</h2><ul>{bolh}</ul></section>' if bolh else ''}
  {f'<p class="tanit-il"><a href="{BLOG}{e(yazi)}">Konu anlatımını ve çözümlü örnekleri sitede oku →</a></p>' if yazi else ''}
  {f'<section class="tanit-diger"><h2>{p["sinif"]}. sınıf {e(p["ders"])} diğer yazılılar</h2><ul>{li(ayni)}</ul></section>' if ayni else ''}
  <section class="tanit-diger"><h2>Diğer sınıfların yazılıları</h2><ul>{li(diger)}</ul></section>
</main>
<footer class="alt-bilgi"><div>
  <a href="../../">Tüm PDF'ler</a>
  <a href="{BLOG}">Ana site</a>
  <a href="{BLOG}/p/gizlilik-politikasi.html">Gizlilik politikası</a>
</div></footer>
<script src="../../js/tema.js"></script>
<script>mfTemaDugme(document.getElementById('tema'));</script>
</body>
</html>
'''

def main():
    L = json.load(open(os.path.join(KOK, 'liste.json'), encoding='utf-8'))['pdfler']
    kd = os.path.join(KOK, 'k')
    if os.path.isdir(kd): shutil.rmtree(kd)
    for p in L:
        os.makedirs(os.path.join(kd, p['id']))
        open(os.path.join(kd, p['id'], 'index.html'), 'w', encoding='utf-8').write(sayfa(p, L))
        for t in p.get('takma', []):   # eski kimliklerin tanıtım sayfası yeni sayfaya yönlenir
            os.makedirs(os.path.join(kd, t), exist_ok=True)
            open(os.path.join(kd, t, 'index.html'), 'w', encoding='utf-8').write(
                f'<!DOCTYPE html><meta charset="utf-8"><title>Taşındı</title><link rel="canonical" href="{SITE}k/{p["id"]}/">'
                f'<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=../{p["id"]}/"><a href="../{p["id"]}/">{e(p["baslik"])}</a>')
    S = sinavlar(L)
    for kim, P in S.items():
        assert not any(q['id'] == kim for q in L), kim
        os.makedirs(os.path.join(kd, kim))
        open(os.path.join(kd, kim, 'index.html'), 'w', encoding='utf-8').write(sinav_sayfa(kim, P, S))
    bugun = datetime.date.today().isoformat()
    son = max([p.get('guncelleme', p.get('eklenme', bugun)) for p in L] or [bugun])
    u = [f'<url><loc>{SITE}</loc><lastmod>{son}</lastmod></url>']
    for p in L:
        t = p.get('guncelleme', p.get('eklenme', bugun))
        if not p.get('yazi'):                       # kanoniği blogda olan tanıtım sayfası sitemap'e girmez
            u.append(f'<url><loc>{SITE}k/{p["id"]}/</loc><lastmod>{t}</lastmod></url>')
        u.append(f'<url><loc>{SITE}{p["dosya"]}</loc><lastmod>{t}</lastmod></url>')
    for kim, P in S.items():
        t = max(q.get('guncelleme', q.get('eklenme', bugun)) for q in P)
        if not any(q.get('yazi') for q in P):
            u.append(f'<url><loc>{SITE}k/{kim}/</loc><lastmod>{t}</lastmod></url>')
    open(os.path.join(KOK, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(u) + '\n</urlset>\n')
    open(os.path.join(KOK, 'robots.txt'), 'w', encoding='utf-8').write(f'User-agent: *\nAllow: /\nDisallow: /g/\n\nSitemap: {SITE}sitemap.xml\n')
    # ana sayfadaki soru sayısı için: sınıf sayfalarındaki soru bankalarının toplamı (gom.js okur)
    banka = {'orta': 0, 'lise': 0}
    for d in glob.glob(os.path.join(KOK, 'blogger/sayfalar/*-sinif*.html')):
        n = sum(int(x) for x in re.findall(r'<a class="kk"[^>]*data-n="(\d+)"', open(d, encoding='utf-8').read()))
        banka['orta' if int(os.path.basename(d).split('-')[0]) < 9 else 'lise'] += n
    json.dump(banka, open(os.path.join(KOK, 'sayi.json'), 'w'))
    print(len(L), 'tanıtım sayfası,', len(S), 'sınav sayfası, sitemap.xml ve robots.txt yazıldı')

if __name__ == '__main__': main()
