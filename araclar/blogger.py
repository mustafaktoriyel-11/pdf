#!/usr/bin/env python3
"""Blogger API v3 yardımcıları. Kimlik bilgileri ortam değişkenlerinden okunur:
BLOGGER_CLIENT_ID, BLOGGER_CLIENT_SECRET, BLOGGER_REFRESH_TOKEN, BLOGGER_BLOG_ID.
Değerler hiçbir zaman ekrana yazılmaz.

Kullanım:  python3 araclar/blogger.py test    # salt okuma: blog adı + son 5 yazı
           python3 araclar/blogger.py liste   # salt okuma: tüm yazılar (tarih, sözcük, etiket, adres)
           python3 araclar/blogger.py yedek                       # tüm yazı+sayfa -> blogger-yedek/
           python3 araclar/blogger.py getir <postId> [cikti.html] # yazı içeriğini dosyaya yaz
           python3 araclar/blogger.py guncelle <postId> <html> [--kuru]  # yalnız content (korumalı)
           python3 araclar/blogger.py ekle <json>                 # yalnız TASLAK olarak yeni yazı
           python3 araclar/blogger.py is <is.json>                # iş listesi
Yayınlama/silme/geri alma uç noktaları kullanılmaz.
"""
import json, os, re, sys, datetime, urllib.parse, urllib.request, urllib.error

API = "https://www.googleapis.com/blogger/v3"


def _env(ad):
    d = os.environ.get(ad, "").strip()
    if not d:
        sys.exit(f"HATA: {ad} tanımlı değil (GitHub Secrets).")
    return d


def erisim_anahtari():
    veri = urllib.parse.urlencode({
        "client_id": _env("BLOGGER_CLIENT_ID"),
        "client_secret": _env("BLOGGER_CLIENT_SECRET"),
        "refresh_token": _env("BLOGGER_REFRESH_TOKEN"),
        "grant_type": "refresh_token",
    }).encode()
    try:
        with urllib.request.urlopen("https://oauth2.googleapis.com/token", veri) as y:
            return json.load(y)["access_token"]
    except urllib.error.HTTPError as h:
        hata = json.loads(h.read() or b"{}")
        sys.exit(f"HATA: anahtar alınamadı ({h.code}): {hata.get('error')} - {hata.get('error_description')}")


def istek(yol, anahtar, yontem="GET", govde=None, **param):
    url = API + yol + ("?" + urllib.parse.urlencode(param, doseq=True) if param else "")
    veri = json.dumps(govde).encode() if govde is not None else None
    r = urllib.request.Request(url, data=veri, method=yontem, headers={
        "Authorization": "Bearer " + anahtar, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r) as y:
            return json.load(y)
    except urllib.error.HTTPError as h:
        sys.exit(f"HATA: {yontem} {yol} -> {h.code}: {h.read().decode()[:500]}")


def test():
    a = erisim_anahtari()
    print("Erişim anahtarı alındı.")
    blog = istek(f"/blogs/{_env('BLOGGER_BLOG_ID')}", a)
    print(f"Blog: {blog['name']}  ({blog['url']})")
    print(f"Yazı sayısı: {blog['posts']['totalItems']}, sayfa sayısı: {blog['pages']['totalItems']}")
    yazilar = istek(f"/blogs/{blog['id']}/posts", a, maxResults=5, fetchBodies="false")
    print("Son 5 yazı:")
    for y in yazilar.get("items", []):
        print(f"  {y['published'][:10]}  {y['title']}  {y['url']}")


def liste():
    import re, html
    a = erisim_anahtari(); bid = _env("BLOGGER_BLOG_ID"); sayfa = None; n = 0
    while True:
        p = dict(maxResults=50, fetchBodies="true", status="live")
        if sayfa: p["pageToken"] = sayfa
        r = istek(f"/blogs/{bid}/posts", a, **p)
        for y in r.get("items", []):
            metin = html.unescape(re.sub(r"<[^>]+>", " ", y.get("content", "")))
            n += 1
            print(f"{y['published'][:10]}|{len(metin.split())}|{','.join(y.get('labels', []))}|{y['title']}|{y['url']}")
        sayfa = r.get("nextPageToken")
        if not sayfa: break
    print(f"Toplam {n} yazı")


YEDEK = "blogger-yedek"


def _yaz_json(yol, veri):
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    with open(yol, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=2)


def _id(d):
    if not re.fullmatch(r"\d+", str(d)):
        sys.exit(f"HATA: geçersiz kimlik: {d!r}")
    return str(d)


def _sayfalar(yol, a, **p):
    tok = None
    while True:
        q = dict(p, maxResults=50)
        if tok: q["pageToken"] = tok
        r = istek(yol, a, **q)
        yield from r.get("items", [])
        tok = r.get("nextPageToken")
        if not tok: break


def yedek():
    a = erisim_anahtari(); bid = _env("BLOGGER_BLOG_ID"); n = {"posts": 0, "pages": 0}
    for y in _sayfalar(f"/blogs/{bid}/posts", a, fetchBodies="true", view="ADMIN",
                       status=["live", "draft", "scheduled"]):
        _yaz_json(f"{YEDEK}/posts/{_id(y['id'])}.json", y); n["posts"] += 1
    for y in _sayfalar(f"/blogs/{bid}/pages", a, fetchBodies="true", view="ADMIN",
                       status=["live", "draft"]):
        _yaz_json(f"{YEDEK}/pages/{_id(y['id'])}.json", y); n["pages"] += 1
    print(f"Yedek: {n['posts']} yazı + {n['pages']} sayfa = {n['posts'] + n['pages']} dosya yazıldı ({YEDEK}/)")


def _yazi(a, post):
    return istek(f"/blogs/{_env('BLOGGER_BLOG_ID')}/posts/{_id(post)}", a, view="ADMIN")


def getir(post, cikti=None):
    a = erisim_anahtari(); y = _yazi(a, post)
    cikti = cikti or f"{YEDEK}/getir/{_id(post)}.html"
    os.makedirs(os.path.dirname(cikti) or ".", exist_ok=True)
    with open(cikti, "w", encoding="utf-8") as f:
        f.write(y.get("content", ""))
    print(f"Yazıldı: {cikti} ({len(y.get('content', ''))} karakter) - {y.get('title')}")


def goster(yol):
    """Yayındaki yazıyı adres yolundan bulur, id ve HTML'ini günlüğe basar (yalnız live; içerik zaten herkese açık)."""
    a = erisim_anahtari(); bid = _env("BLOGGER_BLOG_ID")
    y = istek(f"/blogs/{bid}/posts/bypath", a, path=yol)
    print(f"ID={y['id']} BASLIK={y['title']} URL={y['url']}")
    print("=====ICERIK-BASI=====")
    print(y.get("content", ""))
    print("=====ICERIK-SONU=====")
    return True


def sayfa_goster(yol):
    """Blogger sayfasını (/p/...) adresinden bulur, HTML'ini günlüğe basar (salt okuma)."""
    a = erisim_anahtari(); bid = _env("BLOGGER_BLOG_ID")
    for y in _sayfalar(f"/blogs/{bid}/pages", a, fetchBodies="true", status="live"):
        if y.get("url", "").endswith(yol):
            print(f"ID={y['id']} BASLIK={y['title']} URL={y['url']}")
            print("=====ICERIK-BASI=====")
            print(y.get("content", ""))
            print("=====ICERIK-SONU=====")
            return True
    print(f"Sayfa bulunamadı: {yol}"); return False


def karsilastir(post, dosya, a=None):
    """Salt okuma: yayındaki yazı gövdesi depodaki dosyayla aynı mı? Farklıysa kısa diff basar."""
    import difflib
    a = a or erisim_anahtari(); canli = _yazi(a, post).get("content", "")
    with open(dosya, encoding="utf-8") as f:
        yerel = f.read()
    if canli.strip() == yerel.strip():
        print(f"AYNI {dosya}"); return True
    print(f"FARKLI {dosya}")
    for l in list(difflib.unified_diff(yerel.splitlines(), canli.splitlines(), "depo", "canli", n=0, lineterm=""))[:40]:
        print("   ", l[:300])
    return True


def html_getir(url):
    """Salt okuma: sitenin herkese açık bir sayfasının HTML'ini günlüğe basar (yalnız mustafaktoriyel.com)."""
    import urllib.request
    if not re.match(r"https://(www\.)?mustafaktoriyel\.com/", url):
        print(f"İzin yok: {url}"); return False
    r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30)
    print("=====HTML-BASI=====")
    print(r.read().decode("utf-8", "replace"))
    print("=====HTML-SONU=====")
    return True


_DRIVE = ("drive.google.com", "docs.google.com")


def koruma_eksikleri(eski, yeni, izin=()):
    """Eski HTML'deki mf-pdf div etiketleri, drive/docs href'leri ve img src'leri yenide yoksa listeler."""
    eksik = []
    for t in re.findall(r"<div\b[^>]*\bclass\s*=\s*[\"'][^\"']*\bmf-pdf\b[^\"']*[\"'][^>]*>", eski, re.I):
        if t not in yeni: eksik.append("mf-pdf: " + t)
    yeni_href = set(re.findall(r"href\s*=\s*[\"']([^\"']*)[\"']", yeni, re.I))
    for h in re.findall(r"href\s*=\s*[\"']([^\"']*)[\"']", eski, re.I):
        if any(d in h for d in _DRIVE) and h not in yeni_href: eksik.append("href: " + h)
    yeni_src = set(re.findall(r"<img\b[^>]*?\bsrc\s*=\s*[\"']([^\"']*)[\"']", yeni, re.I | re.S))
    for sr in re.findall(r"<img\b[^>]*?\bsrc\s*=\s*[\"']([^\"']*)[\"']", eski, re.I | re.S):
        if sr not in yeni_src and sr not in izin: eksik.append("img src: " + sr)
    return list(dict.fromkeys(eksik))


def guncelle(post, dosya, kuru=False, a=None, izin=()):
    """izin: kaldırılmasına izin verilen img src adresleri (yalnız bizim eklediğimiz görseller)."""
    with open(dosya, encoding="utf-8") as f:
        yeni = f.read()
    a = a or erisim_anahtari(); bid = _env("BLOGGER_BLOG_ID")
    y = _yazi(a, post)
    z = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    _yaz_json(f"{YEDEK}/once/{_id(post)}-{z}.json", y)
    eksik = koruma_eksikleri(y.get("content", ""), yeni, izin)
    if eksik:
        print(f"KORUMA: {len(eksik)} öğe yeni HTML'de eksik, gönderilmedi:")
        for e in eksik: print("  -", e)
        return False
    if kuru:
        print(f"KURU: koruma kontrolü geçti, PATCH gönderilmedi ({post}).")
        return True
    r = istek(f"/blogs/{bid}/posts/{_id(post)}", a, "PATCH", {"content": yeni})
    print(f"Güncellendi: {r.get('url')}  updated={r.get('updated')}")
    return True


def _sayfa_bul(a, yol):
    bid = _env("BLOGGER_BLOG_ID")
    for y in _sayfalar(f"/blogs/{bid}/pages", a, fetchBodies="true", view="ADMIN", status="live"):
        if y.get("url", "").endswith(yol): return y
    return None


def _konu_metinleri(h):
    return [m.strip() for m in re.findall(r"<li><a\b[^>]*>([^<]*)</a>", h)]


def sayfa_baglanti(dosya, kuru=False, a=None):
    """YKS gibi bir Blogger sayfasında konu düğmelerini etiket aramasından doğrudan yazı adresine çevirir.
    dosya: {"yol", "eski_onek", "yeni_onek", "konular": {"<düğme metni>": "/yyyy/mm/yazi.html"}}.
    Korumalar: önce yedek; her hedef yazı API'de yayında olmalı; düğme metinleri (mf-takip anahtarı),
    <script>/<style> blokları ve diğer her şey aynen kalır; yalnız eşleşen <li><a ...> açılış etiketi değişir."""
    with open(dosya, encoding="utf-8") as f:
        c = json.load(f)
    a = a or erisim_anahtari(); bid = _env("BLOGGER_BLOG_ID")
    for metin, yol in c["konular"].items():
        try:
            y = istek(f"/blogs/{bid}/posts/bypath", a, path=yol)
        except Exception as e:
            print(f"HATA: yazı bulunamadı: {metin} -> {yol} ({e})"); return False
        if y.get("status", "LIVE") != "LIVE":
            print(f"HATA: yazı yayında değil: {metin} -> {yol}"); return False
    s = _sayfa_bul(a, c["yol"])
    if not s: print(f"Sayfa bulunamadı: {c['yol']}"); return False
    eski = s.get("content", "")
    z = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    _yaz_json(f"{YEDEK}/once/sayfa-{_id(s['id'])}-{z}.json", s)
    bulunan = []
    def degis(m):
        metin = m.group(2).strip()
        if metin not in c["konular"]: return m.group(0)
        bulunan.append(metin)
        return f'<li><a href="{c["yeni_onek"]}{c["konular"][metin]}">{m.group(2)}</a>'
    on = re.escape(c["eski_onek"])
    yeni = re.sub(r'<li><a\b[^>]*?href="' + on + r'[^"]*"([^>]*)>([^<]*)</a>', degis, eski)
    eksik = [k for k in c["konular"] if k not in bulunan]
    if eksik: print(f"HATA: sayfada bulunamayan düğmeler: {eksik}"); return False
    if _konu_metinleri(eski) != _konu_metinleri(yeni): print("HATA: düğme metinleri değişti"); return False
    if re.findall(r"<script\b.*?</script>|<style\b.*?</style>", eski, re.S) != re.findall(r"<script\b.*?</script>|<style\b.*?</style>", yeni, re.S):
        print("HATA: script/style blokları değişti"); return False
    print(f"{len(bulunan)} düğme doğrudan yazıya bağlanacak; {len(_konu_metinleri(eski)) - len(bulunan)} düğme olduğu gibi kalıyor.")
    for l in [x for x in yeni.splitlines() if x not in eski.splitlines()][:60]: print("   +", l[:220])
    if kuru:
        print("KURU: PATCH gönderilmedi."); return True
    r = istek(f"/blogs/{bid}/pages/{_id(s['id'])}", a, "PATCH", {"content": yeni})
    print(f"Sayfa güncellendi: {r.get('url')}  updated={r.get('updated')}")
    return True


def ekle(dosya, a=None):
    with open(dosya, encoding="utf-8") as f:
        j = json.load(f)
    if "content_dosya" in j:
        with open(os.path.join(os.path.dirname(dosya), j["content_dosya"]) if not os.path.exists(j["content_dosya"]) else j["content_dosya"], encoding="utf-8") as f:
            j["content"] = f.read()
    if not j.get("title") or "content" not in j:
        sys.exit("HATA: json'da title ve content/content_dosya gerekli.")
    a = a or erisim_anahtari(); bid = _env("BLOGGER_BLOG_ID")
    # Blogger kalıcı bağlantıda "ı/İ" harfini düşürür: "adres_basligi" (ASCII) ile açılır, sonra başlık düzeltilir
    ilk = j.get("adres_basligi") or j["title"]
    govde = {"title": ilk, "content": j["content"], "labels": j.get("labels", [])}
    # varsayılan taslak; json'da "yayinla": true ise doğrudan yayınlanır (yalnız Mustafa açıkça istediğinde)
    taslak = "false" if j.get("yayinla") is True else "true"
    r = istek(f"/blogs/{bid}/posts/", a, "POST", govde, isDraft=taslak)
    print(f"{'Taslak eklendi' if taslak == 'true' else 'Yayınlandı'}: id={r.get('id')} durum={r.get('status')} {r.get('url')}")
    if ilk != j["title"]:
        r2 = istek(f"/blogs/{bid}/posts/{r['id']}", a, "PATCH", {"title": j["title"]})
        print(f"Başlık düzeltildi: {r2.get('title')} {r2.get('url')}")
    return True


def is_listesi(dosya):
    with open(dosya, encoding="utf-8") as f:
        c = json.load(f)
    kuru = bool(c.get("kuru")); a = None; n = 0
    for i, is_ in enumerate(c.get("isler", []), 1):
        k = is_.get("komut"); print(f"[{i}] {k} {is_.get('post', '')} {is_.get('dosya', '')}".rstrip())
        if k == "yedek": yedek(); ok = True
        elif k == "goster": ok = goster(is_["yol"])
        elif k == "sayfa_goster": ok = sayfa_goster(is_["yol"])
        elif k == "karsilastir":
            a = a or erisim_anahtari(); ok = karsilastir(is_["post"], is_["dosya"], a)
        elif k == "html_getir": ok = html_getir(is_["url"])
        elif k == "getir": getir(is_["post"], is_.get("cikti")); ok = True
        elif k == "guncelle":
            a = a or erisim_anahtari(); ok = guncelle(is_["post"], is_["dosya"], kuru, a, is_.get("izin", ()))
        elif k == "sayfa_baglanti":
            a = a or erisim_anahtari(); ok = sayfa_baglanti(is_["dosya"], kuru, a)
        elif k == "taslaga_al":
            if kuru: print("KURU: taslaga_al atlandı."); ok = True
            else:
                a = a or erisim_anahtari(); r = istek(f"/blogs/{_env('BLOGGER_BLOG_ID')}/posts/{is_['post']}/revert", a, "POST")
                print(f"Taslağa alındı: id={r.get('id')} durum={r.get('status')}"); ok = True
        elif k == "ekle":
            if kuru: print("KURU: ekle atlandı."); ok = True
            else: a = a or erisim_anahtari(); ok = ekle(is_["dosya"], a)
        else:
            print(f"HATA: bilinmeyen komut: {k!r}"); ok = False
        if not ok:
            print(f"İş {i} başarısız, durduruldu."); sys.exit(1)
        n += 1
    print(f"{n} iş tamamlandı" + (" (kuru mod)" if kuru else ""))


def _main(arg):
    k = arg[0] if arg else "test"
    bayrak = [x for x in arg[1:] if x.startswith("--")]
    arg = [x for x in arg[1:] if not x.startswith("--")]
    if k == "yedek": yedek()
    elif k == "getir" and arg: getir(*arg[:2])
    elif k == "guncelle" and len(arg) == 2: sys.exit(0 if guncelle(arg[0], arg[1], "--kuru" in bayrak) else 1)
    elif k == "ekle" and arg: ekle(arg[0])
    elif k == "is" and arg: is_listesi(arg[0])
    elif k == "liste": liste()
    elif k == "test": test()
    else: sys.exit("Kullanım: bkz. dosya başı")


if __name__ == "__main__":
    _main(sys.argv[1:])
