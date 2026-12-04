#!/usr/bin/env python3
"""Kullanım: python3 kaynak/bas.py girdi.html cikti.pdf  (Playwright Chromium, A4). Python playwright yoksa Node sürümü (bas.js) çalışır.
HTML'de <meta name="qr" content="URL"> varsa alt bilgiye bu adrese giden QR ve çoğaltma notu konur."""
import sys, os, re, base64, subprocess
if len(sys.argv) != 3: sys.exit(__doc__)
d = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ, NODE_PATH=os.environ.get("NODE_PATH", "/opt/node-tools/node_modules"))


def qr_svg(url):
    from reportlab.graphics.barcode.qr import QrCodeWidget
    w = QrCodeWidget(url, barLevel="L"); w.draw(); q = w.qr; n = q.getModuleCount(); b = 1
    yol = "".join(f"M{c + b} {r + b}h1v1h-1z" for r in range(n) for c in range(n) if q.isDark(r, c))
    s = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {n + 2 * b} {n + 2 * b}' shape-rendering='crispEdges'>"
         f"<rect width='100%' height='100%' fill='#fff'/><path d='{yol}' fill='#000'/></svg>")
    return "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()


m = re.search(r'<meta name="qr" content="([^"]+)"', open(sys.argv[1], encoding="utf-8").read())
if m: env["MF_QR"] = qr_svg(m.group(1))
sys.exit(subprocess.call(["node", os.path.join(d, "bas.js"), sys.argv[1], sys.argv[2]], env=env))
