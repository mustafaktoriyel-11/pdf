"""Konu yazısı, şekil görselleri ve kapak: özet HTML'inden üretilir. Kullanım: python3 yazi.py 9-mutlak-deger ..."""
import json, os, re, subprocess, sys
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.dirname(os.path.dirname(D))
S = 'https://pdf.mustafaktoriyel.com'; B = 'https://www.mustafaktoriyel.com'
def slug(a): return a.lower().replace(' ', '-')
JS = r'''() => [...document.querySelectorAll('.kutu')].map(k => {
  const temiz = e => { if (!e) return ''; const c = e.cloneNode(true);
    c.querySelectorAll('svg').forEach(x => x.remove());
    [...c.querySelectorAll('.frac')].reverse().forEach(f => { const [a, b] = f.children;
      const p = x => /[ +−·]/.test(x.textContent.trim()) ? '(' + x.innerHTML + ')' : x.innerHTML; f.replaceWith(Object.assign(document.createElement('span'), {innerHTML: p(a) + '/' + p(b)})); });
    c.querySelectorAll('.sinir').forEach(x => x.replaceWith(x.textContent));
    c.querySelectorAll('table').forEach(t => { t.setAttribute('style', 'border-collapse:collapse;margin:8px auto'); t.querySelectorAll('td,th').forEach(h => h.setAttribute('style', 'border:1px solid #b9c4f2;padding:3px 10px;text-align:center')); });
    c.querySelectorAll('*').forEach(x => x.removeAttribute('class')); return c.innerHTML.trim(); };
  const o = k.querySelector('.h'), y = o.querySelector('.y'), d = k.querySelector('.hata .d'), s = k.querySelectorAll('.hata .s');
  const n = k.querySelector('.ust-k > .kural:last-child'); const nc = n.cloneNode(true); nc.querySelector('b') && nc.querySelector('b').remove();
  const bir = d.childNodes[0] ? d.cloneNode(true) : d; bir.querySelector('br') && bir.querySelector('br').remove(); const acik = bir.querySelector('span'); const ac = acik ? temiz(acik) : ''; acik && acik.remove();
  const ex = o.cloneNode(true); ex.querySelector('b.et').remove(); ex.querySelector('.y').remove();
  return {ad: k.querySelector('.bas').textContent.replace(/^\d+\.\s*/, ''), kural: temiz(k.querySelector('.ust-k > .kural')), neden: temiz(nc),
    soru: temiz(ex), coz: [...y.children].map(temiz), hata: temiz(bir), aciklama: ac, dogru: temiz(s[1]).replace(/<b[^>]*>✓<\/b>\s*/, '')};
})'''
def kisa_ad(m): return f"{m['g']} sinif {m['kisa']}"
# Blogger'ın farklı açtığı adresler
OZEL = {'9 sinif denklem esitsizlik problem ozeti': '/2026/12/9-sinif-denklem-esitsizlik-problem-ozeti.html'}
def yol(m):
    if kisa_ad(m) in OZEL: return OZEL[kisa_ad(m)]
    a = slug(kisa_ad(m))
    while len(a) > 39: a = a.rsplit('-', 1)[0]   # Blogger uzun adresi sözcük sınırından kısaltıyor
    return '/2026/12/' + a + '.html'
def uret(ad):
    m = json.load(open(f'{D}/k/{ad}.json', encoding='utf-8')); g, k = m['g'], m['k']
    AD = f'{g}-sinif-{k}'; OZ, TS = AD + '-konu-ozeti', AD + '-test'
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = br.new_page(device_scale_factor=2, viewport={'width': 760, 'height': 1000})
        pg.goto(f'file://{KOK}/kaynak/{OZ}/konu-ozeti.html'); pg.wait_for_load_state('load')
        K = pg.evaluate(JS)
        sekil = {}; kapak = None
        for i, kt in enumerate(pg.query_selector_all('.kutu')):
            e = kt.query_selector('.ust-k > .yandan, .ust-k > .yan, .ust-k > svg, .ust-k > .sekil')
            if e and len(sekil) < 4:
                bb = e.bounding_box(); f = f'gorsel/{AD}-{len(sekil)+1}.png'; e.screenshot(path=f'{KOK}/{f}')
                sekil[i] = (f, round(bb['width']), round(bb['height']))
            sv = kt.query_selector('.ust-k svg')
            if sv and not kapak:
                kapak = sv.evaluate('s => ({v: s.getAttribute("viewBox"), i: s.innerHTML})')
        br.close()
    if not kapak:
        t = re.sub('<[^>]+>', '', m['formul']); fs = min(52, int(720 / max(len(t), 1)))
        t = re.sub('<sup>(.*?)</sup>([^<]*)', lambda g: f'<tspan dy="-{fs*.4:.0f}" font-size="{fs*.65:.0f}">{g.group(1)}</tspan><tspan dy="{fs*.4:.0f}">{g.group(2)}</tspan>', m['formul'])
        kapak = {'v': '0 0 420 290', 'i': f'<rect x="20" y="75" width="380" height="140" rx="20" fill="#eef1fc" stroke="#0b1a7a" stroke-width="3"/><text x="210" y="{145+fs//3}" text-anchor="middle" font-size="{fs}" font-weight="bold" fill="#0b1a7a">{t}</text>'}
    x0, y0, w, h = map(float, kapak['v'].split()); o = min(420 / w, 290 / h)
    open(f'{KOK}/kaynak/gorsel/cizim/{AD}.svg', 'w', encoding='utf-8').write(f'<svg viewBox="{kapak["v"]}" width="{w*o:.0f}" height="{h*o:.0f}" font-family="R">{kapak["i"]}</svg>')
    j = f'{KOK}/kaynak/gorsel/konular.json'; L = json.load(open(j, encoding='utf-8'))
    kayit = {'ad': AD, 'etiket': f'{g}. Sınıf · Matematik', 'baslik': m['ad'], 'alt': '<b>Konu Özeti</b> + 20 Soruluk Test', 'formul': m['formul']}
    if not any(x['ad'] == AD for x in L):
        t = open(j, encoding='utf-8').read().rstrip(); assert t.endswith(']')
        open(j, 'w', encoding='utf-8').write(t[:-1].rstrip() + ',\n' + '\n'.join(' ' + l for l in json.dumps(kayit, ensure_ascii=False, indent=1).split('\n')) + '\n]\n')
    subprocess.run(['python3', 'araclar/gorsel.py', AD], cwd=KOK, check=True, capture_output=True)
    Y = (f'<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="{g}. sınıf {m["ad"]} konu özeti ve testi" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>\n'
         f'<p>{m["giris"]}</p>\n<p>Anlatım, Türkiye Yüzyılı Maarif Modeli {g}. sınıf matematik programına göre hazırlandı.</p>\n'
         f'<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">{m["ad"]} – Konu Özeti (PDF)</a></div>\n<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">{m["ad"]} – Test (PDF)</a></div>\n')
    for i, x in enumerate(K):
        Y += f'<h2>{x["ad"]}</h2>\n<p><strong>{x["kural"]}</strong></p>\n'
        if i in sekil:
            f, w, h = sekil[i]
            Y += f'<p style="text-align:center"><img src="{S}/{f}" alt="{x["ad"]} konusunu anlatan şekil" width="{w*2}" height="{h*2}" loading="lazy" style="width:100%;max-width:{min(w, 640)}px;height:auto;border-radius:12px" /></p>\n'
        Y += f'<p>{x["neden"]}</p>\n<p><strong>Örnek:</strong> {x["soru"]}</p>\n<p>' + '<br />'.join(x['coz']) + '</p>\n'
    Y += '<h2>Sık yapılan hatalar</h2>\n<ul>\n' + ''.join(f'<li><strong>{x["hata"].rstrip(".:")}:</strong> {x["aciklama"]} <strong>Doğrusu:</strong> {x["dogru"]}</li>\n' for x in K) + '</ul>\n'
    Y += ('<h2>Nasıl çalışmalısın?</h2>\n<ol>\n<li>Özette her sayfayı oku, “Sen dene” sorularını kâğıtta çöz.</li>\n<li>Örnekleri çözümü kapatarak yeniden çöz.</li>\n'
          '<li>Testteki 20 soruyu 40 dakika süre tutarak çöz, sonra 2 açık uçlu soruyu adım adım yaz.</li>\n<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili sayfaya dön.</li>\n</ol>\n'
          f'<h2>Bu konudan önce neyi bilmelisin?</h2>\n<p>{m["onbil"]}</p>\n<p>Diğer konular için <a href="{B}/p/{g}-sinif-matematik.html">{g}. sınıf matematik sayfasına</a> bak.</p>\n')
    open(f'{KOK}/blogger/yazilar/{AD}.html', 'w', encoding='utf-8').write(Y)
    print(AD, 'yazı', len(re.sub('<[^>]+>', ' ', Y).split()), 'sözcük', len(sekil), 'şekil')
if __name__ == '__main__':
    for a in sys.argv[1:]: uret(a)
