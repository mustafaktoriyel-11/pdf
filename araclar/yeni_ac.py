"""blogger/ekler/yeni.json'daki yeni yazı ve sayfaları sırayla açar. Adres ASCII başlıkla oluşur, sonra gerçek başlık yazılır.
Aynı adres zaten varsa açmaz. İçerideki site bağlantılarının hepsi yayında (ya da bu listede) olmalı."""
import hashlib, json, re, sys, time
from blogger import _env, _sayfalar, erisim_anahtari, istek
S = "https://www.mustafaktoriyel.com"; c = json.load(open("blogger/ekler/yeni.json", encoding="utf-8"))
a = erisim_anahtari(); bid = _env("BLOGGER_BLOG_ID")
def sabirli(*arg, **kw):
    """Blogger hız sınırında (429) 10 dakika bekleyip yeniden dener; en çok 2 saat."""
    for _ in range(12):
        try: return istek(*arg, **kw)
        except SystemExit as h:
            if "-> 429" not in str(h): raise
            print("SINIR: 10 dakika bekleniyor", flush=True); time.sleep(600)
    return istek(*arg, **kw)
def canli():
    return {y["url"].replace("http://", "https://"): y for t in ("posts", "pages") for y in _sayfalar(f"/blogs/{bid}/{t}", a, fetchBodies="false", view="ADMIN", status="live")}
v = canli(); hedef = {S + y["yol"] for y in c["yeni"]}; kotu = 0
for y in c["yeni"]:
    y["content"] = open(y["dosya"], encoding="utf-8").read()
    for h in set(re.findall(r'href="(' + re.escape(S) + r'/[^"#]+)', y["content"])):
        if h not in v and h not in hedef: print("ÖLÜ BAĞLANTI", y["yol"], h); kotu += 1
    print("VAR" if S + y["yol"] in v else "AÇILACAK", y["tur"], y["yol"], "|", y["title"], len(y["content"]))
sha = lambda x: hashlib.sha256(x.strip().encode()).hexdigest()
for g in c.get("guncelle", []):
    s = istek(f"/blogs/{bid}/{g.get('tur','pages')}/{v[S + g['yol']]['id']}", a); g["s"] = s; g["yeni"] = open(g["dosya"], encoding="utf-8").read()
    g["bas"] = g.get("title") or s["title"]; ayni = sha(s["content"]) == sha(g["yeni"]); g["ayni"] = ayni and g["bas"] == s["title"]
    if not ayni and sha(s["content"]) != g["eski_sha"]: print("HATA: canlı içerik beklenen değil", g["yol"]); kotu += 1
    for h in set(re.findall(r'href="(' + re.escape(S) + r'/[^"#]+)', g["yeni"])):
        if h not in v and h not in hedef: print("ÖLÜ BAĞLANTI", g["yol"], h); kotu += 1
    print("ZATEN" if g["ayni"] else "GÜNCELLENECEK", g["yol"])
if kotu: sys.exit(1)
if c["kuru"]: print("KURU: hiçbir şey yazılmadı"); sys.exit(0)
for y in c["yeni"]:
    if S + y["yol"] in v: print("ATLANDI", y["yol"]); continue
    time.sleep(c.get("ara", 0)); a = erisim_anahtari()  # anahtar 1 saatte düşer
    g = {"title": y["adres_basligi"], "content": y["content"]}
    if y["tur"] == "posts": g["labels"] = y["labels"]
    r = sabirli(f"/blogs/{bid}/{y['tur']}", a, "POST", g, isDraft="false")
    r = sabirli(f"/blogs/{bid}/{y['tur']}/{r['id']}", a, "PATCH", {"title": y["title"]})
    ok = r["url"].replace("http://", "https://") == S + y["yol"] and r["title"] == y["title"] and r["content"].strip() == y["content"].strip()
    print("TAMAM" if ok else "FARK", r["url"], "|", r["title"], "| durum", r.get("status"))
    if not ok:
        x, z = y["content"].strip(), r["content"].strip()
        i = next((k for k, (m, n) in enumerate(zip(x, z)) if m != n), min(len(x), len(z)))
        print("AYRIM", i, len(x), len(z), "|", repr(x[max(i-60, 0):i+80]), "|", repr(z[max(i-60, 0):i+80]))
        adres = r["url"].replace("http://", "https://") == S + y["yol"] and r["title"] == y["title"]
        if not adres or abs(len(x) - len(z)) > len(x) // 50: sys.exit(1)
for g in c.get("guncelle", []):
    if g["ayni"]: continue
    a = erisim_anahtari()
    r = sabirli(f"/blogs/{bid}/{g.get('tur','pages')}/{g['s']['id']}", a, "PATCH", {"title": g["bas"], "content": g["yeni"]}); ok = r["content"].strip() == g["yeni"].strip() and r["url"] == g["s"]["url"] and r["title"] == g["bas"]
    print("TAMAM" if ok else "FARK", r["url"])
    if not ok: sys.exit(1)
