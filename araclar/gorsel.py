#!/usr/bin/env python3
"""Blog yazıları için 1200x630 kapak görselleri.
Kullanım: python3 araclar/gorsel.py [ad ...]   (ad yoksa hepsi)
Girdi: kaynak/gorsel/konular.json + kaynak/gorsel/cizim/<ad>.svg ; çıktı: gorsel/<ad>.jpg
İsteğe bağlı "tema": "turuncu" (geometri) / "yesil" (problemler); yoksa mavi (matematik).
Adres: https://pdf.mustafaktoriyel.com/gorsel/<ad>.jpg"""
import json, os, sys, subprocess
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
G = os.path.join(K, "kaynak", "gorsel")
konular = json.load(open(os.path.join(G, "konular.json"), encoding="utf-8"))
secim = set(sys.argv[1:])
sablon = open(os.path.join(G, "sablon.html"), encoding="utf-8").read()
env = dict(os.environ, NODE_PATH=os.environ.get("NODE_PATH", "/opt/node-tools/node_modules"))
os.makedirs(os.path.join(K, "gorsel"), exist_ok=True)
for k in konular:
    if secim and k["ad"] not in secim: continue
    h = sablon
    for a in ("etiket", "baslik", "alt", "formul"): h = h.replace("{{%s}}" % a, k[a])
    h = h.replace("{{tema}}", k.get("tema", ""))
    h = h.replace("{{svg}}", open(os.path.join(G, "cizim", k["ad"] + ".svg"), encoding="utf-8").read())
    gecici = os.path.join(G, "_gecici.html")
    open(gecici, "w", encoding="utf-8").write(h)
    cikti = os.path.join(K, "gorsel", k["ad"] + ".jpg")
    subprocess.run(["node", os.path.join(G, "bas.js"), gecici, cikti], env=env, check=True)
    os.remove(gecici)
    print(f"{cikti}  {os.path.getsize(cikti)//1024} KB")
