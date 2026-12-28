"""Kuyruktan en çok 5 yazıyı yayın listesine koyup gönderir ve sonucu yazar."""
import json, os, subprocess, sys, time
D = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.dirname(os.path.dirname(D)); os.chdir(KOK)
R = 'mustafaktoriyel-11/pdf'; kj = f'{D}/kuyruk.json'; Q = json.load(open(kj, encoding='utf-8'))
grup, kalan = Q[:5], Q[5:]
if not grup: sys.exit('kuyruk boş')
json.dump(dict(kuru=False, yeni=grup, guncelle=[]), open('blogger/ekler/yeni.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(kalan, open(kj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(subprocess.run(['sh', f'{D}/it.sh', f'Maarif konu yazıları ({len(grup)}) yayın (Mustafa istedi)'], capture_output=True, text=True).stdout)
h = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(); i = ''
for _ in range(20):
    time.sleep(6)
    r = json.loads(subprocess.check_output(['gh', 'run', 'list', '--repo', R, '--workflow', 'blogger-yeni.yml', '--limit', '5', '--json', 'databaseId,headSha']))
    i = next((str(x['databaseId']) for x in r if x['headSha'] == h), '')
    if i: break
subprocess.run(['gh', 'run', 'watch', i, '--repo', R, '--interval', '10'], capture_output=True)
log = subprocess.run(['gh', 'run', 'view', i, '--repo', R, '--log'], capture_output=True, text=True).stdout
import re
print('\n'.join(re.sub('.*Z ', '', l) for l in log.splitlines() if re.search('TAMAM|Yayınlandı|FARK|HATA|ÖLÜ|ATLA|429|##\\[error', l)))
yj = f'{D}/yayinda.json'; Y = json.load(open(yj)) if os.path.exists(yj) else []
ok = [g['yol'] for g in grup if re.search('TAMAM [^ ]*' + re.escape(g['yol']), log) or 'ATLA' in log and g['yol'] in log]
json.dump(sorted(set(Y + ok)), open(yj, 'w'), indent=1)
if len(ok) < len(grup):
    kalan = [g for g in grup if g['yol'] not in ok] + kalan; json.dump(kalan, open(kj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('yayınlanan', len(ok), '· kuyrukta kalan', len(kalan))
