#!/usr/bin/env python3
"""Blogger API v3 yardımcıları. Kimlik bilgileri ortam değişkenlerinden okunur:
BLOGGER_CLIENT_ID, BLOGGER_CLIENT_SECRET, BLOGGER_REFRESH_TOKEN, BLOGGER_BLOG_ID.
Değerler hiçbir zaman ekrana yazılmaz.

Kullanım:  python3 araclar/blogger.py test    # salt okuma: blog adı + son 5 yazı
           python3 araclar/blogger.py liste   # salt okuma: tüm yazılar (tarih, sözcük, etiket, adres)
"""
import json, os, sys, urllib.parse, urllib.request, urllib.error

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
    url = API + yol + ("?" + urllib.parse.urlencode(param) if param else "")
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


if __name__ == "__main__":
    {"test": test, "liste": liste}.get(sys.argv[1] if len(sys.argv) > 1 else "test", test)()
