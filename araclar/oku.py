"""Salt okuma: seçili sayfaların ham içeriğini ve canlı ana sayfaların HTML'ini günlüğe basar."""
import base64, gzip, json, urllib.request
from blogger import _env, _sayfalar, erisim_anahtari
S = "https://www.mustafaktoriyel.com"; a = erisim_anahtari(); bid = _env("BLOGGER_BLOG_ID"); d = {}
for y in _sayfalar(f"/blogs/{bid}/pages", a, view="ADMIN"):
    d[y.get("url", "?").replace("http://", "https://").replace(S, "")] = {"title": y["title"], "status": y.get("status"), "content": y.get("content", "")}
for u in ("/", "/p/lgs.html", "/p/yks.html"):
    try: d["canli:" + u] = urllib.request.urlopen(urllib.request.Request(S + u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read().decode()
    except Exception as e: d["canli:" + u] = "HATA " + str(e)
b = base64.b64encode(gzip.compress(json.dumps(d, ensure_ascii=False).encode())).decode()
print("LISTEBAS")
for i in range(0, len(b), 4000): print("B:" + b[i:i+4000])
print("LISTESON")
