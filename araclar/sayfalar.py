#!/usr/bin/env python3
"""liste.json'dan her PDF için arama motoruna uygun tanıtım sayfası (k/<id>/index.html),
sitemap.xml ve robots.txt üretir. ekle.py sonunda kendiliğinden çağrılır; elle de çalışır:
    python3 araclar/sayfalar.py
"""
import json, os, shutil, html, datetime

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://pdf.mustafaktoriyel.com/'
BLOG = 'https://www.mustafaktoriyel.com'
GRUP = {'TYT': 'TYT', 'AYT': 'AYT', 'Yazılı': 'Yazılıya hazırlık'}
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
    bas = (f"{p['sinif']}. sınıf {p['ders']} {yazili_adi(p)}ya hazırlık {'testi' if p['tur'] == 'Yazılı testi' else ne}, {ogretim_yili(p)}" if p.get('sinif')
           else f"{p['sinav']} {p['ders']} {p['unite']} {ne}")
    ek = []
    if p.get('soru'): ek.append(f"{p['soru']} soru" + (f", {p['sure_dk']} dakika" if p.get('sure_dk') else ''))
    ek.append(f"{p['sayfa']} sayfa PDF")
    s = bas[0].upper() + bas[1:] + ' (' + ', '.join(ek) + ').'
    if p.get('bolumler'): s += ' Konular: ' + ', '.join(p['bolumler'][:6]) + '.'
    return s + ' Ücretsiz oku ya da indir.'

IK_AC = '<svg class="ikon" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>'
IK_IN = '<svg class="ikon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>'

def sayfa(p, L):
    by = {q['id']: q for q in L}
    url = f"{SITE}k/{p['id']}/"
    baslik = p['baslik'] if not p.get('sinav') in ('TYT', 'AYT') else f"{p['sinav']} {p['baslik']}"
    sbaslik = f"{baslik} ({ogretim_yili(p)})" if p.get('sinif') else baslik      # <title>/og:title
    il = by.get(p.get('ilgili'))
    grup = [q for q in L if q['sinav'] == p['sinav'] and q['id'] != p['id']]
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": baslik, "description": aciklama(p),
          "url": url, "inLanguage": "tr", "learningResourceType": p['tur'], "educationalLevel": GRUP.get(p['sinav'], p['sinav']),
          "about": p['unite'] if p.get('sinav') in ('TYT', 'AYT') else p['ders'], "isAccessibleForFree": True,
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
    bilgi = [e(p['tur'])] + ([f"{p['soru']} soru"] if p.get('soru') else []) + ([f"{p['sure_dk']} dk"] if p.get('sure_dk') else []) + [f"{p['sayfa']} sayfa"]
    diger = ''.join(f'<li><a href="../{e(q["id"])}/">{e(q["baslik"])}</a></li>' for q in grup)
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(sbaslik)} PDF | MustaFaktoriyel</title>
<meta name="description" content="{e(aciklama(p))}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{e(sbaslik)} PDF">
<meta property="og:description" content="{e(aciklama(p))}">
<meta property="og:image" content="{SITE}{e(p['kapak'])}">
<meta property="og:url" content="{url}">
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
  <nav class="yol" aria-label="Konum"><a href="../../">Konu PDF'leri</a> <span aria-hidden="true">›</span> <a href="../../?s={e(p['sinav'])}">{e(GRUP.get(p['sinav'], p['sinav']))}</a></nav>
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
      {f'<p class="tanit-il"><a href="{BLOG}{e(p["yazi"])}">Konu yazısını sitede oku →</a></p>' if p.get('yazi') else ''}
    </div>
  </div>
  {f'<section class="tanit-bol"><h2>Bu PDF&#39;te neler var?</h2><ul>{bol}</ul></section>' if bol else ''}
  <section class="tanit-diger"><h2>Diğer {e(GRUP.get(p['sinav'], p['sinav']))} PDF&#39;leri</h2><ul>{diger}</ul></section>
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
    bugun = datetime.date.today().isoformat()
    son = max([p.get('guncelleme', p.get('eklenme', bugun)) for p in L] or [bugun])
    u = [f'<url><loc>{SITE}</loc><lastmod>{son}</lastmod></url>']
    for p in L:
        t = p.get('guncelleme', p.get('eklenme', bugun))
        u.append(f'<url><loc>{SITE}k/{p["id"]}/</loc><lastmod>{t}</lastmod></url>')
        u.append(f'<url><loc>{SITE}{p["dosya"]}</loc><lastmod>{t}</lastmod></url>')
    open(os.path.join(KOK, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(u) + '\n</urlset>\n')
    open(os.path.join(KOK, 'robots.txt'), 'w', encoding='utf-8').write(f'User-agent: *\nAllow: /\nDisallow: /g/\n\nSitemap: {SITE}sitemap.xml\n')
    print(len(L), 'tanıtım sayfası, sitemap.xml ve robots.txt yazıldı')

if __name__ == '__main__': main()
