"""Yayınlanmış konu yazılarında “Sık yapılan hatalar” başlığını açıklamadan ayırır; canlıya 5'erli günceller."""
import glob, hashlib, json, os, re, subprocess, sys, time
D = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.dirname(os.path.dirname(D)); os.chdir(KOK)
sys.path.insert(0, D); sys.dont_write_bytecode = True
from yazi import JS, yol
from playwright.sync_api import sync_playwright
R = 'mustafaktoriyel-11/pdf'; G = []
with sync_playwright() as p:
    br = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = br.new_page()
    for j in sorted(glob.glob(f'{D}/k/*.json')):
        m = json.load(open(j, encoding='utf-8')); AD = f"{m['g']}-sinif-{m['k']}"; f = f'blogger/yazilar/{AD}.html'
        pg.goto(f'file://{KOK}/kaynak/{AD}-konu-ozeti/konu-ozeti.html'); s = open(f, encoding='utf-8').read(); eski = hashlib.sha256(s.strip().encode()).hexdigest()
        for x in pg.evaluate(JS):
            a = f'<li>{x["hata"]} {x["aciklama"]} <strong>Doğrusu:</strong>'; assert a in s, (AD, a)
            s = s.replace(a, f'<li><strong>{x["hata"].rstrip(".:")}:</strong> {x["aciklama"]} <strong>Doğrusu:</strong>')
        open(f, 'w', encoding='utf-8').write(s); G.append(dict(tur='posts', yol=yol(m), dosya=f, eski_sha=eski))
    br.close()
y = 'kaynak/maarif-akis/yazi.py'; t = open(y, encoding='utf-8').read(); a = "f'<li>{x[\"hata\"]} {x[\"aciklama\"]} <strong>"; assert a in t
open(y, 'w', encoding='utf-8').write(t.replace(a, "f'<li><strong>{x[\"hata\"].rstrip(\".:\")}:</strong> {x[\"aciklama\"]} <strong>"))
print(len(G), 'yazı', flush=True)
for i in range(0, len(G), 5):
    json.dump(dict(kuru=False, yeni=[], guncelle=G[i:i+5]), open('blogger/ekler/yeni.json', 'w'), ensure_ascii=False, indent=1)
    subprocess.run(['sh', f'{D}/it.sh', 'Maarif yazıları: hata listesi biçimi'], capture_output=True, check=True)
    h = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(); r = ''
    for _ in range(30):
        time.sleep(6)
        L = json.loads(subprocess.check_output(['gh', 'run', 'list', '--repo', R, '--workflow', 'blogger-yeni.yml', '--limit', '5', '--json', 'databaseId,headSha']))
        r = next((str(x['databaseId']) for x in L if x['headSha'] == h), '')
        if r: break
    subprocess.run(['gh', 'run', 'watch', r, '--repo', R, '--interval', '10'], capture_output=True)
    log = subprocess.run(['gh', 'run', 'view', r, '--repo', R, '--log'], capture_output=True, text=True).stdout
    n = len(re.findall(r'Z TAMAM ', log)); print(i, n, flush=True)
    if n != len(G[i:i+5]): print('\n'.join(l for l in log.splitlines() if re.search('HATA|FARK|429|ÖLÜ|error', l))[:2000]); sys.exit(1)
