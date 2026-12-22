#!/usr/bin/env python3
"""Salt okuma: herkese açık sayfaların SEO denetimi. Kimlik bilgisi kullanmaz, siteye yazmaz."""
import re, time, html, urllib.request, urllib.error, collections
UA = {"User-Agent": "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/130 Mobile Safari/537.36"}
K = "https://www.mustafaktoriyel.com"
def al(u):
    t = time.time()
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40) as r:
            return r.status, r.geturl(), r.read().decode("utf-8", "replace"), time.time() - t, dict(r.headers)
    except urllib.error.HTTPError as h: return h.code, u, h.read().decode("utf-8", "replace"), time.time() - t, dict(h.headers)
    except Exception as e: return 0, u, str(e), 0, {}
def bul(p, h):
    m = re.search(p, h, re.I | re.S); return html.unescape(m.group(1)).strip() if m else ""
def yol(u): return re.sub(r"^https?://(www\.)?mustafaktoriyel\.com", "", u).split("#")[0].split("?")[0]
print("ROBOTS", al(K + "/robots.txt")[2].replace("\n", " / "))
U = []
for s in ("/sitemap.xml", "/sitemap-pages.xml"):
    st, _, x, _, _ = al(K + s); l = re.findall(r"<loc>(.*?)</loc>", x); print("SITEMAP", s, st, len(l)); U += l
U = [K + "/"] + U; gelen = collections.defaultdict(set); S = {}
for u in U:
    st, son, h, sn, hd = al(u)
    ana = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", h, flags=re.S | re.I)
    m = re.search(r"class=['\"]mf-govde['\"]>(.*?)</article>", ana, re.S); g = m.group(1) if m else ""
    w = re.findall(r"\w+", html.unescape(re.sub(r"<[^>]+>", " ", g)).lower())
    p = yol(u) or "/"; S[p] = w
    ic = [yol(html.unescape(x)) for x in re.findall(r"href=['\"]([^'\"]+)", ana) if re.match(r"(https?://(www\.)?mustafaktoriyel\.com)?/", x)]
    gi = [yol(html.unescape(x)) for x in re.findall(r"href=['\"]([^'\"]+)", g) if re.match(r"(https?://(www\.)?mustafaktoriyel\.com)?/", x)]
    for x in set(ic): gelen[x].add(p)
    print(f"SAYFA|{p}|{st}|sn={sn:.1f}|kb={len(h)//1024}|kelime={len(w)}|govdeIc={len({x for x in gi if x.startswith('/2')})}|ld={len(re.findall('application/ld.json',h))}|robots={bul(r'<meta[^>]*name=.robots.[^>]*content=.([^>]*?).[ /]*>',h)}|canon={'OK' if yol(bul(r'<link[^>]*href=.([^ >]*?). rel=.canonical',h))==(p) else bul(r'<link[^>]*canonical[^>]*>',h) or 'YOK?'}|desc={bul(r'<meta content=.([^>]*?). name=.description',h)[:90]}|T={bul(r'<title>(.*?)</title>',h)}|xr={hd.get('X-Robots-Tag','')}")
print("GELEN bağlantı (kaç sayfadan):")
for p in S: print(f"GELEN|{len(gelen[p]-{p})}|{p}")
def par(w): return {tuple(w[i:i+5]) for i in range(len(w)-4)}
P = {p: par(w) for p, w in S.items() if len(w) > 200}; b = []
L = list(P)
for i in range(len(L)):
    for j in range(i): 
        k = len(P[L[i]] & P[L[j]]); b.append((k / min(len(P[L[i]]), len(P[L[j]])), L[i], L[j]))
for o, x, y in sorted(b, reverse=True)[:12]: print(f"BENZER|{o:.0%}|{x}|{y}")
c = collections.Counter(t for s in P.values() for t in s)
for t, n in c.most_common(400)[::25]: print("KALIP|", n, " ".join(t))
for p, s in P.items(): print(f"ORTAK|{sum(1 for t in s if c[t]>=5)/len(s):.0%}|{p}")
for u in ("http://mustafaktoriyel.com/", "https://mustafaktoriyel.com/", K + "/2026/12/kenarortay-konu-ozeti-30-yeni-nesil-soru.html?m=1", "https://pdf.mustafaktoriyel.com/", "https://pdf.mustafaktoriyel.com/robots.txt", "https://pdf.mustafaktoriyel.com/k/tyt-kenarortay-konu-ozeti/", "https://odak.mustafaktoriyel.com/"):
    st, son, h, sn, hd = al(u); print("DIGER|", u, st, son, "canon=", bul(r"<link[^>]*rel=.canonical.[^>]*href=.([^'\" >]*)", h) or bul(r"<link[^>]*href=.([^'\" >]*)[^>]*rel=.canonical", h), "robots=", bul(r"<meta[^>]*name=.robots.[^>]*>", h) , "T=", bul(r"<title>(.*?)</title>", h), h[:200].replace("\n", " / ") if u.endswith("txt") else "")
