#!/usr/bin/env python3
"""Bölüm ve üniversite sayfaları. Kullanım: python3 uret.py veri.json cikti_klasoru
veri: site-veri/tercih-veri-2026.json. sira.json (program kodu -> başarı sırası) varsa sıra sütunu eklenir."""
import sys, os, re, json, random, collections, statistics, html
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image, ImageDraw, ImageFont
from metin import BOLUMLER, UNILER

veri, cik = sys.argv[1], sys.argv[2]
V = json.load(open(veri, encoding="utf-8"))
SIRA = json.load(open("sira.json")) if os.path.exists("sira.json") else {}
os.makedirs(cik + "/g", exist_ok=True); os.makedirs(cik + "/s", exist_ok=True)
F = "/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf"
for w in ("Regular", "Bold"): font_manager.fontManager.addfont(F % w)
plt.rcParams["font.family"] = "Poppins"

TURAD = {0: "TYT", 1: "Sayısal", 2: "Eşit Ağırlık", 3: "Sözel", 4: "Dil"}
UT = {0: "Devlet", 1: "Vakıf", 2: "KKTC", 3: "Yurt dışı", 4: "Yurt dışı"}
RENK = {"saglik": ("#0f4c5c", "#12806f", "#e8a13a"), "yazilim": ("#141b3f", "#3b36b0", "#38c6d9"),
        "muhendis": ("#1f2937", "#374a67", "#f08a24"), "yapi": ("#3d2b1f", "#8a5a3b", "#e9c46a"),
        "bilim": ("#2a1650", "#6a3fa0", "#7ee0b5"), "ogretmen": ("#0b3d2e", "#1d6b4f", "#f2c14e"),
        "hukuk": ("#3b0d18", "#7d1f32", "#d9b56d"), "insan": ("#33224a", "#8b4a7c", "#ffb4a2"),
        "yonetim": ("#06283d", "#1363df", "#ffd166"), "sozel": ("#143d36", "#4f6f52", "#e6cf8b"),
        "sanat": ("#4a1c10", "#b0462a", "#ffd9a0"), "dil": ("#10254a", "#2f5d9f", "#ff8a65")}


def tr_buyuk(s): return s.replace("i", "İ").replace("ı", "I").upper()


def baslik(s):
    def kel(w):
        if w.startswith("("): return "(" + kel(w[1:])
        if "-" in w: return "-".join(kel(x) for x in w.split("-"))
        if w.rstrip(")") in ("KKTC", "TOBB", "TED", "MEF", "OSTİM"): return w
        k = w.replace("I", "ı").replace("İ", "i").lower()
        if k in ("ve",): return k
        return tr_buyuk(k[:1]) + k[1:]
    return " ".join(kel(w) for w in s.split())


def sehir(u):
    m = re.search(r"\(([^)]*)\)\s*$", u)
    if m: return baslik(m.group(1).replace("KKTC-", ""))
    ilk = u.split()[0]
    if ilk in ("İSTANBUL", "ANKARA", "İZMİR"): return baslik(ilk)
    if ilk == "BURSA": return "Bursa"
    return baslik(ilk.split("-")[0])


def kok(p): return re.sub(r"\s*\(.*", "", p).strip()


class P:
    def __init__(s, r):
        s.kod, ui, fi, pi, s.tur, s.kont, s.yer, t = r[:8]
        s.uni, s.fak, s.ad, s.ut = V["u"][ui], V["f"][fi], V["p"][pi], V["ut"][ui]
        s.puan = t / 100 if t else None
        s.sira = SIRA.get(str(s.kod))
        a = s.ad
        if s.ut == 0: s.grup = "Devlet"
        elif s.ut == 1:
            s.grup = "Vakıf burslu" if "(Burslu)" in a else "Vakıf indirimli" if "İndirimli" in a else "Vakıf ücretli"
        else: s.grup = UT[s.ut]


TUM = [P(r) for r in V["d"]]


def say(n): return f"{n:,}".replace(",", ".")
def pn(x): return f"{x:.2f}".replace(".", ",")
def e(s): return html.escape(s)


# ---------- görseller ----------
def font(w, b): return ImageFont.truetype(F % b, w)


def sar(d, metin, fnt, en):
    sat, cur = [], ""
    for k in metin.split():
        dene = (cur + " " + k).strip()
        if d.textlength(dene, font=fnt) > en and cur: sat.append(cur); cur = k
        else: cur = dene
    return sat + [cur]


def motif(d, alan, x, y, renk, rng):
    """alana özel çizim, (x,y) merkezli yaklaşık 300x300"""
    w = 14
    if alan == "saglik":
        d.line([(x-170, y), (x-80, y), (x-50, y-90), (x, y+110), (x+40, y-50), (x+70, y), (x+170, y)], fill=renk, width=w, joint="curve")
        d.ellipse([x-175, y-175, x+175, y+175], outline=renk, width=5)
    elif alan == "yazilim":
        for i in range(5):
            yy = y-120+i*60; x0 = x-150+rng.choice([0, 40, 80])
            d.rounded_rectangle([x0, yy, x0+rng.randint(120, 260), yy+22], 11, fill=renk if i % 2 == 0 else "#ffffff")
    elif alan == "muhendis":
        import math
        for cx, cy, r, n in ((x-50, y-30, 100, 12), (x+85, y+85, 62, 9)):
            pts = []
            for i in range(n*4):
                a = i/(n*4)*2*math.pi; rr = r + (20 if i % 4 < 2 else 0)
                pts.append((cx+rr*math.cos(a), cy+rr*math.sin(a)))
            d.polygon(pts, outline=renk, width=w); d.ellipse([cx-28, cy-28, cx+28, cy+28], outline=renk, width=w)
    elif alan == "yapi":
        for i, h in enumerate([140, 260, 200, 310]):
            x0 = x-160+i*86; d.rectangle([x0, y+160-h, x0+64, y+160], outline=renk, width=8)
            for yy in range(y+160-h+22, y+140, 42): d.rectangle([x0+18, yy, x0+46, yy+16], fill=renk)
    elif alan == "bilim":
        for a in (0, 60, 120):
            katman = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
            ImageDraw.Draw(katman).ellipse([20, 140, 380, 260], outline=renk, width=10)
            katman = katman.rotate(a, resample=Image.BICUBIC)
            d._image.paste(katman, (x-200, y-200), katman)
        d.ellipse([x-30, y-30, x+30, y+30], fill=renk)
    elif alan == "ogretmen":
        d.polygon([(x-180, y-40), (x, y-120), (x+180, y-40), (x, y+40)], outline=renk, width=w)
        d.arc([x-110, y-60, x+110, y+130], 0, 180, fill=renk, width=w)
        d.line([(x+180, y-40), (x+180, y+90)], fill=renk, width=8); d.ellipse([x+165, y+85, x+195, y+120], fill=renk)
    elif alan == "hukuk":
        d.line([(x, y-150), (x, y+150)], fill=renk, width=w); d.line([(x-150, y-100), (x+150, y-100)], fill=renk, width=w)
        d.line([(x-80, y+150), (x+80, y+150)], fill=renk, width=w)
        for s in (-150, 150):
            d.line([(x+s, y-100), (x+s-60, y+30)], fill=renk, width=6); d.line([(x+s, y-100), (x+s+60, y+30)], fill=renk, width=6)
            d.chord([x+s-70, y-20, x+s+70, y+80], 0, 180, fill=renk)
    elif alan == "insan":
        for i in range(9): r = 30+i*18; d.arc([x-r, y-r, x+r, y+r], i*47, i*47+250, fill=renk, width=9)
    elif alan == "yonetim":
        for i, h in enumerate([80, 140, 110, 220, 290]):
            d.rounded_rectangle([x-170+i*72, y+150-h, x-120+i*72, y+150], 10, fill=renk)
    elif alan == "sozel":
        for dx in (-1, 1):
            d.polygon([(x, y-90), (x+dx*170, y-130), (x+dx*170, y+90), (x, y+130)], outline=renk, width=10)
            for i in range(4): d.line([(x+dx*30, y-50+i*40), (x+dx*140, y-80+i*40)], fill=renk, width=6)
    elif alan == "sanat":
        d.ellipse([x-150, y-150, x+150, y+150], outline=renk, width=w); d.ellipse([x-95, y-95, x+95, y+95], outline=renk, width=6)
        d.line([(x-205, y-140), (x-205, y+150)], fill=renk, width=w); d.line([(x+205, y-140), (x+205, y+150)], fill=renk, width=w)
    else:
        for bx, by, t in ((x-170, y-130, "Aa"), (x-20, y+0, "Bb")):
            d.rounded_rectangle([bx, by, bx+200, by+130], 30, outline=renk, width=10)
            d.text((bx+100, by+65), t, font=font(64, "Bold"), fill=renk, anchor="mm")


def monogram(d, x, y, renk, harf):
    d.ellipse([x-175, y-175, x+175, y+175], outline=renk, width=10); d.ellipse([x-150, y-150, x+150, y+150], outline=renk, width=3)
    d.text((x, y), harf, font=font(130 if len(harf) < 3 else 100 if len(harf) < 4 else 78, "Bold"), fill=renk, anchor="mm")


HARF = ["İÜ", "İÜC", "İTÜ", "BÜ", "YTÜ", "MÜ", "AÜ", "HÜ", "ODTÜ", "GÜ", "EÜ", "DEÜ", "AÜ", "BUÜ", "AKÜ", "ÇÜ", "ERÜ", "ATA", "KTÜ", "OMÜ"]


def zemin(c1, c2):
    a, b = Image.new("RGB", (1200, 630), c1), Image.new("RGB", (1200, 630), c2)
    m = Image.linear_gradient("L").resize((1600, 1600)).rotate(35).crop((200, 485, 1400, 1115))
    return Image.composite(b, a, m)


def kapak(yol, duzen, alan, ust, ad, alt, rozet, rng, harf=None):
    ciz = (lambda d, a, x, y, c, g: monogram(d, x, y, c, harf)) if harf else motif
    c1, c2, vur = RENK[alan]
    im = zemin(c1, c2); d = ImageDraw.Draw(im)
    def yaz_ad(x, y, en, boy, renk, orta=False):
        while True:
            f = font(boy, "Bold"); sat = sar(d, ad, f, en)
            if (len(sat) <= 3 and all(d.textlength(t, font=f) <= en for t in sat)) or boy < 36: break
            boy -= 4
        for t in sat:
            d.text((x, y), t, font=f, fill=renk, anchor="ma" if orta else "la"); y += int(boy*1.18)
        return y
    if duzen == 0:      # solda yazı, sağda çizim
        d.text((70, 70), ust, font=font(28, "Regular"), fill=vur)
        y = yaz_ad(70, 140, 660, 78, "white"); d.text((70, y+10), alt, font=font(36, "Regular"), fill="white")
        d.text((70, 540), rozet, font=font(28, "Bold"), fill=vur); ciz(d, alan, 950, 310, vur, rng)
    elif duzen == 1:    # açık panel, altta renk şeridi
        d.rectangle([0, 0, 1200, 630], fill="#f7f5ef"); d.rectangle([0, 0, 470, 630], fill=c1)
        ciz(d, alan, 235, 300, vur, rng)
        d.text((525, 80), ust, font=font(26, "Regular"), fill=c2)
        y = yaz_ad(525, 145, 630, 72, c1); d.text((525, y+10), alt, font=font(34, "Regular"), fill=c2)
        d.rounded_rectangle([525, 505, 545+d.textlength(rozet, font=font(28, "Bold"))+20, 565], 14, fill=c2)
        d.text((545, 535), rozet, font=font(28, "Bold"), fill="white", anchor="lm")
    elif duzen == 2:    # ortalı
        motif_im = Image.new("RGB", (1200, 630), c1)
        im.paste(Image.blend(im, motif_im, 0.0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([40, 40, 1160, 590], 28, outline=vur, width=5)
        d.text((600, 95), ust, font=font(28, "Regular"), fill=vur, anchor="ma")
        y = yaz_ad(600, 185, 980, 84, "white", True)
        d.text((600, y+18), alt, font=font(36, "Regular"), fill="white", anchor="ma")
        d.text((600, 540), rozet, font=font(28, "Bold"), fill=vur, anchor="mm")
    else:               # üstte çizim köşede, altta büyük yazı
        d.ellipse([760, -220, 1420, 440], fill=c1); ciz(d, alan, 990, 200, vur, rng)
        d.rectangle([70, 80, 150, 92], fill=vur); d.text((70, 120), ust, font=font(28, "Regular"), fill="white")
        y = yaz_ad(70, 240, 660, 80, "white"); d.text((70, y+6), alt, font=font(36, "Regular"), fill=vur)
        d.text((70, 570), rozet, font=font(26, "Bold"), fill="white", anchor="lm")
    d.text((1110, 575) if duzen == 2 else (1150, 600), "mustafaktoriyel.com", font=font(20, "Regular"), fill=c2 if duzen == 1 else "#e8e8f0", anchor="rs")
    im.save(yol, quality=88)


def kisa(u): return baslik(re.sub(r"\s*\(.*\)", "", u)).replace(" Üniversitesi", " Ü.")


def eksen(ax, izgara="x"):
    for k in ("top", "right", "left"): ax.spines[k].set_visible(False)
    ax.tick_params(length=0, labelsize=12); ax.grid(axis=izgara, color="#e6e6ee"); ax.set_axisbelow(True)


def kaydet(fig, yol, bas):
    fig.text(0.02, 0.985, bas, fontsize=15, fontweight="bold", va="top")
    fig.text(0.98, 0.008, "mustafaktoriyel.com · ÖSYM 2026 verisi", fontsize=9, color="#777", ha="right")
    fig.savefig(yol, dpi=110, pil_kwargs={"quality": 88}); plt.close(fig)


def g_ilk(yol, L, etiket, bas, renk, cubuk):
    L = L[::-1]
    fig, ax = plt.subplots(figsize=(7.4, 6.6))
    y = range(len(L)); v = [p.puan for p in L]; alt = max(min(v) - (max(v)-min(v))*0.6 - 8, 100)
    ax.hlines(y, alt, v, color="#cfd2e0", lw=2); ax.scatter(v, y, s=110 if cubuk else 160, color=renk, marker="o" if cubuk else "D", zorder=3)
    for i, x in enumerate(v): ax.text(x+(max(v)-alt)*0.03, i, pn(x), va="center", fontsize=11)
    ax.set_yticks(list(y)); ax.set_yticklabels([etiket(p) for p in L], fontsize=10.5)
    ax.set_xlim(alt, max(v)+(max(v)-alt)*0.14); eksen(ax)
    fig.subplots_adjust(left=.45, right=.97, top=.91, bottom=.07); kaydet(fig, yol, bas)


def g_dagilim(yol, L, bas, renk):
    v = [p.puan for p in L]; lo = int(min(v)//20*20); hi = int(max(v)//20*20+20)
    fig, ax = plt.subplots(figsize=(7.4, 4.6))
    n, _, b = ax.hist(v, bins=range(lo, hi+1, 20), color=renk, rwidth=.88)
    for x, k in zip(b, n):
        if k: ax.text(x.get_x()+x.get_width()/2, k, int(k), ha="center", va="bottom", fontsize=10)
    ax.set_xlabel("Taban puan aralığı", fontsize=11); eksen(ax, "y"); ax.set_yticks([]); ax.spines["left"].set_visible(False)
    ax.set_xticks(range(lo, hi+1, 40))
    fig.subplots_adjust(left=.03, right=.98, top=.87, bottom=.15); kaydet(fig, yol, bas)


def g_cubuk(yol, ciftler, bas, renk, fmt=say, not_=None):
    ciftler = ciftler[::-1]
    fig, ax = plt.subplots(figsize=(7.4, 1.5 + .48*len(ciftler)))
    v = [c[1] for c in ciftler]; ax.barh(range(len(v)), v, color=renk, height=.6)
    for i, x in enumerate(v): ax.text(x+max(v)*.012, i, fmt(x), va="center", fontsize=11)
    ax.set_yticks(range(len(v))); ax.set_yticklabels([c[0] for c in ciftler]); ax.set_xticks([]); ax.set_xlim(0, max(v)*1.15)
    eksen(ax); ax.spines["bottom"].set_visible(False)
    h = fig.get_figheight(); fig.subplots_adjust(left=.34, right=.97, top=1-.65/h, bottom=.3/h); kaydet(fig, yol, bas)


def g_halka(yol, ciftler, bas, renkler, orta):
    fig, ax = plt.subplots(figsize=(7.4, 4.4))
    ax.pie([c[1] for c in ciftler], colors=renkler, startangle=90, counterclock=False, wedgeprops=dict(width=.34, edgecolor="white", linewidth=2))
    ax.text(0, 0, orta, ha="center", va="center", fontsize=15, fontweight="bold")
    t = sum(c[1] for c in ciftler)
    ax.legend([f"{a}: {say(b)} (%{round(100*b/t)})" for a, b in ciftler], loc="center left", bbox_to_anchor=(1.0, .5), frameon=False, fontsize=12)
    fig.subplots_adjust(left=0, right=.55, top=.88, bottom=.04); kaydet(fig, yol, bas)


# ---------- tablo ve metin ----------
def tablo(L, ilk):
    sira = any(p.sira for p in L)
    bas = "<tr><th>" + ilk + "</th><th>Taban</th>" + ("<th>Sıra</th>" if sira else "") + "<th>Kont.</th></tr>"
    sat = []
    for p in L:
        if ilk == "Üniversite":
            ek = re.findall(r"\(([^)]*)\)", p.ad)
            a = f"<b>{e(baslik(p.uni))}</b><small>{e(baslik(p.fak))}{' · ' + e(', '.join(ek)) if ek else ''}</small>"
        else: a = f"<b>{e(p.ad)}</b><small>{e(baslik(p.fak))} · {TURAD[p.tur]}</small>"
        s = f"<td>{say(p.sira) if p.sira else '–'}</td>" if sira else ""
        sat.append(f"<tr><td>{a}</td><td>{pn(p.puan) if p.puan else 'Dolmadı' if p.yer == 0 else '–'}</td>{s}<td>{p.kont}</td></tr>")
    return f"<table class='bs-t'>{bas}{''.join(sat)}</table>"


def sec(rng, *a): return rng.choice(a)


def linkler(diger):
    d = "".join(f"<li><a href='https://www.mustafaktoriyel.com/p/{s}.html'>{e(a)} taban puanları</a></li>" for s, a in diger)
    return ("<div class='bs-d'><a href='https://www.mustafaktoriyel.com/p/2027-yks-tercih-robotu.html'>Tercih Robotu</a>"
            "<a href='https://www.mustafaktoriyel.com/p/yks-puan-hesaplama.html'>YKS Puan Simülatörü</a></div>"
            f"<h2>Bunlara da bak</h2><ul>{d}</ul>"
            "<p class='bs-not'>Kaynak: ÖSYM 2026-YKS yerleştirme sonuçları (en küçük puanlar). Taban puan geçmiş yılın sonucudur, "
            "2027 için garanti değildir. Tercihten önce güncel kılavuzu kontrol et.</p>")


def img(ad, alt): return f"<img src='g/{ad}' alt='{e(alt)}' loading='lazy'/>"


def sirala(L): return sorted(L, key=lambda p: (-(p.puan or 0), p.uni))


KISA = {"elektrik-elektronik-muhendisligi": "elektrik-elektronik", "fizyoterapi-ve-rehabilitasyon": "fizyoterapi",
        "ilkogretim-matematik-ogretmenligi": "ilkogretim-matematik", "rehberlik-ve-psikolojik-danismanlik": "rehberlik-pdr",
        "gastronomi-ve-mutfak-sanatlari": "gastronomi", "istanbul-universitesi-cerrahpasa": "cerrahpasa",
        "istanbul-teknik-universitesi": "itu", "karadeniz-teknik-universitesi": "ktu"}


def adres(dos):
    """Blogger sayfa adresini yaklaşık 39 harfte kırpar; 38'i geçme."""
    d = KISA.get(dos, dos)
    for son in ("-taban-puanlari-2026", "-taban-puanlari", "-taban"):
        if len(d + son) <= (36 if son.endswith("2026") else 38): return d + son
    raise ValueError(dos)


def bolum(i, b):
    dos, ad, tur, alan, baraj, giris, uyari = b
    rng = random.Random(dos)
    L = sirala([p for p in TUM if kok(p.ad) == ad and p.tur == tur])
    D = [p for p in L if p.puan]
    kont, yer = sum(p.kont for p in L), sum(min(p.yer, p.kont) for p in L)
    unis = len({p.uni for p in L})
    dev = [p for p in D if p.grup == "Devlet"]
    ust, alt_ = D[0], D[-1]
    ortanca = statistics.median(p.puan for p in dev) if dev else None
    renk = RENK[alan][1]; slug = adres(dos)
    kap = f"{dos}-kapak.jpg"
    kapak(f"{cik}/g/{kap}", i % 4, alan, "2026 YKS YERLEŞTİRME", ad, "taban puanları", f"{unis} üniversite · {TURAD[tur]} puanı", rng)
    ozet = sec(rng,
        f"2026 yerleştirmesinde {ad} için {unis} üniversitede {len(L)} ayrı program açıldı; toplam kontenjan {say(kont)}.",
        f"Geçen yerleştirmede {say(kont)} {ad} kontenjanı vardı. Bunlar {unis} üniversiteye ve {len(L)} program satırına dağılıyordu.",
        f"Listede {len(L)} farklı {ad} programı var ({unis} üniversite, {say(kont)} kontenjan).")
    uc = sec(rng,
        f"En yüksek taban {pn(ust.puan)} ile {baslik(ust.uni)}, en düşük taban ise {pn(alt_.puan)} ile {baslik(alt_.uni)} programında oluştu.",
        f"Makasın üst ucunda {pn(ust.puan)} puanla {baslik(ust.uni)}, alt ucunda {pn(alt_.puan)} puanla {baslik(alt_.uni)} duruyor.",
        f"Puanlar {pn(alt_.puan)} ({baslik(alt_.uni)}) ile {pn(ust.puan)} ({baslik(ust.uni)}) arasında değişti.")
    ort = sec(rng, f"Devlet programlarının yarısı {pn(ortanca)} puanın üstünde, yarısı altında kapattı.",
              f"Devlet üniversitelerinde ortadaki (ortanca) taban {pn(ortanca)}.") if ortanca else ""
    dol = (f"Kontenjanların tamamına yakını doldu." if yer >= .99*kont else
           f"{say(kont)} kontenjanın {say(yer)} tanesine yerleşme oldu; {say(kont-yer)} sandalye ilk yerleştirmede boş kaldı.")
    bar = (f"<p class='bs-u'><b>Sıra şartı:</b> 2026 kılavuzunda {ad} için {TURAD[tur]} puanında ilk {say(baraj)} içinde olma koşulu vardı. "
           "Puanın yetse bile bu sıranın dışındaysan tercih edemezsin.</p>") if baraj else ""
    # görseller: her sayfada farklı üçlü
    def g_a():
        sec_ = []; gor = set()
        for p in dev:
            if p.uni not in gor: gor.add(p.uni); sec_.append(p)
        sec_ = sec_[:12] if len(sec_) >= 8 else D[:12]
        n = f"{dos}-ilk.jpg"; g_ilk(f"{cik}/g/{n}", sec_, lambda p: kisa(p.uni)[:30], f"{ad}: en yüksek tabanlı devlet üniversiteleri", renk, i % 2 == 0)
        return f"<h2>Zirvedeki devlet üniversiteleri</h2>{img(n, ad + ' en yüksek taban puanları')}"
    def g_b():
        n = f"{dos}-dagilim.jpg"; g_dagilim(f"{cik}/g/{n}", D, f"{ad}: programların puana göre dağılımı", renk)
        cnt = collections.Counter(int(p.puan//20*20) for p in D).most_common(1)[0]
        return (f"<h2>Programlar hangi puanda toplanıyor?</h2>{img(n, ad + ' taban puan dağılımı')}"
                f"<p>En kalabalık dilim {cnt[0]}–{cnt[0]+20} arası: {cnt[1]} program burada kapattı.</p>")
    def g_c():
        c = collections.Counter()
        for p in L: c[sehir(p.uni)] += p.kont
        n = f"{dos}-sehir.jpg"; g_cubuk(f"{cik}/g/{n}", c.most_common(8), f"{ad}: en çok kontenjan hangi şehirde?", RENK[alan][0])
        a, b_ = c.most_common(1)[0]
        return f"<h2>Şehirler</h2>{img(n, ad + ' kontenjanlarının şehirlere dağılımı')}<p>En geniş kapı {e(a)}: toplam {say(b_)} kontenjan.</p>"
    def g_d():
        c = collections.Counter()
        for p in L: c[p.grup] += p.kont
        c = c.most_common()
        n = f"{dos}-tur.jpg"
        g_halka(f"{cik}/g/{n}", c, f"{ad}: kontenjanın türlere dağılımı", [RENK[alan][1], RENK[alan][2], RENK[alan][0], "#9aa0b5", "#c9ccda", "#5f6478", "#e1e3ec"][:len(c)], say(kont))
        return f"<h2>Devlet mi, vakıf mı?</h2>{img(n, ad + ' devlet ve vakıf kontenjanları')}"
    hepsi = {"a": g_a, "b": g_b, "c": g_c, "d": g_d}
    plan = ["ab", "ac", "bd", "ad", "bc", "cd"][i % 6]
    if i % 5 == 0: plan = plan[::-1]
    bloklar = [hepsi[k]() for k in plan]
    liste = f"<h2>Tüm programlar ({len(L)})</h2><details><summary>Listeyi aç</summary>{tablo(L, 'Üniversite')}</details>"
    parcalar = [
        [f"<p>{e(giris)}</p>", f"<p>{ozet} {uc} {ort}</p>", bar, bloklar[0], bloklar[1], f"<h2>Tercih etmeden önce</h2><p>{e(uyari)} {dol}</p>", liste],
        [f"<p>{ozet} {uc}</p>", bloklar[0], f"<h2>Bu bölüm sana göre mi?</h2><p>{e(giris)}</p>", bar, bloklar[1], f"<p class='bs-u'>{e(uyari)}</p>", f"<p>{ort} {dol}</p>", liste],
        [f"<p>{e(giris)} {e(uyari)}</p>", bar, f"<h2>2026 tablosu kısaca</h2><ul class='bs-k'><li><b>{len(L)}</b> program</li><li><b>{say(kont)}</b> kontenjan</li><li><b>{pn(ust.puan)}</b> en yüksek</li><li><b>{pn(alt_.puan)}</b> en düşük</li></ul>", f"<p>{uc} {ort}</p>", bloklar[0], bloklar[1], f"<p>{dol}</p>", liste],
    ][i % 3]
    return slug, f"{ad} Taban Puanları 2026", kap, "".join(parcalar)


def uni(i, u):
    dos, veriad, ad, giris, uyari = u
    rng = random.Random(dos)
    L = sirala([p for p in TUM if p.uni == veriad])
    assert L, veriad
    D = [p for p in L if p.puan]
    Lis = [p for p in L if p.tur]; On = [p for p in L if not p.tur]
    kont, yer = sum(p.kont for p in L), sum(min(p.yer, p.kont) for p in L)
    alan = ["yonetim", "saglik", "muhendis", "bilim", "ogretmen", "hukuk", "yazilim", "sozel", "dil", "yapi"][i % 10]
    renk = RENK[alan][1]; slug = adres(dos); kap = f"{dos}-kapak.jpg"
    kapak(f"{cik}/g/{kap}", (i + 2) % 4, alan, "2026 YKS YERLEŞTİRME", ad, "taban puanları", f"{sehir(veriad)} · {len(L)} program", rng, HARF[i])
    ozet = sec(rng,
        f"2026 yerleştirmesinde {ad} listesinde {len(L)} program ve {say(kont)} kontenjan vardı.",
        f"{ad} geçen yerleştirmede {say(kont)} kontenjan açtı; bunlar {len(L)} programa dağılıyordu.",
        f"Bu sayfada {len(L)} programın tamamı var. Toplam kontenjan {say(kont)}.")
    ayrim = f"{len(Lis)} lisans, {len(On)} ön lisans programı." if On else "Listedeki programların hepsi lisans."
    tepe = {}
    for t in (1, 2, 3, 4):
        x = [p for p in D if p.tur == t]
        if x: tepe[t] = x[0]
    zirve = "".join(f"<li><b>{TURAD[t]}:</b> {e(p.ad)}, {pn(p.puan)}</li>" for t, p in tepe.items())
    zirve = f"<h2>Her puan türünün zirvesi</h2><ul>{zirve}</ul>"
    def g_a():
        t = max((1, 2, 3), key=lambda t: sum(p.tur == t for p in D))
        sec_ = []; gor = set()
        for p in D:
            if p.tur == t and kok(p.ad) not in gor: gor.add(kok(p.ad)); sec_.append(p)
        n = f"{dos}-ilk.jpg"; g_ilk(f"{cik}/g/{n}", sec_[:12], lambda p: kok(p.ad).replace(" Mühendisliği", " Müh.")[:34], f"En yüksek tabanlı {TURAD[t]} bölümleri", renk, i % 2 == 1)
        return f"<h2>{TURAD[t]} puanıyla öne çıkan bölümler</h2>{img(n, ad + ' en yüksek taban puanlı bölümler')}"
    def g_b():
        c = collections.Counter()
        for p in L: c[TURAD[p.tur] if p.tur else "TYT (ön lisans)"] += p.kont
        n = f"{dos}-tur.jpg"
        g_halka(f"{cik}/g/{n}", c.most_common(), "Kontenjan hangi puan türünde?", [RENK[alan][1], RENK[alan][2], RENK[alan][0], "#9aa0b5", "#d3d5e0"][:len(c)], say(kont))
        return f"<h2>Puan türlerine göre kontenjan</h2>{img(n, ad + ' kontenjanlarının puan türlerine dağılımı')}"
    def g_c():
        c = collections.Counter()
        for p in L: c[baslik(p.fak)] += p.kont
        kis = lambda s: s if len(s) <= 30 else s[:29] + "…"
        n = f"{dos}-fakulte.jpg"; g_cubuk(f"{cik}/g/{n}", [(kis(a), b) for a, b in c.most_common(8)], "En çok öğrenci alan birimler", RENK[alan][0])
        return f"<h2>Fakülteler</h2>{img(n, ad + ' en çok kontenjanlı fakülteleri')}"
    def g_d():
        n = f"{dos}-dagilim.jpg"; g_dagilim(f"{cik}/g/{n}", [p for p in D if p.tur], "Lisans programlarının puan dağılımı", renk)
        return f"<h2>Puan dağılımı</h2>{img(n, ad + ' lisans taban puan dağılımı')}"
    hepsi = {"a": g_a, "b": g_b, "c": g_c, "d": g_d}
    plan = ["ac", "ab", "cd", "ad", "cb", "bd"][i % 6]
    bloklar = [hepsi[k]() for k in plan]
    dol = "Kontenjanların tamamına yakını doldu." if yer >= .99*kont else f"İlk yerleştirmede {say(kont-yer)} kontenjan boş kaldı."
    liste = f"<h2>Tüm programlar ({len(L)})</h2><details><summary>Listeyi aç</summary>{tablo(L, 'Program')}</details>"
    parcalar = [
        [f"<p>{e(giris)}</p>", f"<p>{ozet} {ayrim}</p>", bloklar[0], zirve, bloklar[1], f"<h2>Tercih etmeden önce</h2><p>{e(uyari)} {dol}</p>", liste],
        [f"<p>{ozet} {ayrim}</p>", zirve, f"<h2>Üniversiteyi tanı</h2><p>{e(giris)}</p>", bloklar[0], bloklar[1], f"<p class='bs-u'>{e(uyari)} {dol}</p>", liste],
        [f"<p>{e(giris)} {e(uyari)}</p>", bloklar[0], f"<p>{ozet} {ayrim} {dol}</p>", bloklar[1], zirve, liste],
    ][(i + 1) % 3]
    return slug, f"{ad} Taban Puanları 2026", kap, "".join(parcalar)


CSS = """<style>.bs img{width:100%;height:auto;border-radius:12px;margin:6px 0}.bs-t{width:100%;border-collapse:collapse;font-size:13px}
.bs-t td,.bs-t th{border-bottom:1px solid #dde;padding:6px 4px;text-align:right;vertical-align:top}.bs-t td:first-child,.bs-t th:first-child{text-align:left}
.bs-t small{display:block;opacity:.7}.bs-u{border-left:4px solid #FF8A1F;padding:8px 12px;background:rgba(255,138,31,.09)}
.bs-k{list-style:none;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:8px}.bs-k li{border:1px solid #dde;border-radius:10px;padding:10px}.bs-k b{display:block;font-size:20px}
.bs-d a{display:block;text-align:center;padding:12px;margin:8px 0;border-radius:10px;background:#1E3BD6;color:#fff!important;text-decoration:none;font-weight:700}
.bs-not{font-size:12px;opacity:.75}</style>"""

B = [bolum(i, b) for i, b in enumerate(BOLUMLER)]
U = [uni(i, u) for i, u in enumerate(UNILER)]
kayit = []
for grup, adlar in ((B, [b[1] for b in BOLUMLER]), (U, [u[2] for u in UNILER])):
    for i, (slug, bas, kap, govde) in enumerate(grup):
        diger = [(grup[j][0], adlar[j]) for j in ((i+1) % len(grup), (i+7) % len(grup), (i+13) % len(grup))]
        h = f"{CSS}<div class='bs'><p><img src='g/{kap}' alt='{e(bas)}'/></p>{govde}{linkler(diger)}</div>"
        open(f"{cik}/s/{slug}.html", "w", encoding="utf-8").write(h)
        kayit.append(dict(slug=slug, baslik=bas, kapak=kap))
json.dump(kayit, open(f"{cik}/liste.json", "w"), ensure_ascii=False)
print(len(kayit), "sayfa;", len(os.listdir(cik + "/g")), "görsel")
