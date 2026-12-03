#!/usr/bin/env python3
"""Kullanım: python3 kaynak/bas.py girdi.html cikti.pdf  (Playwright Chromium, A4). Python playwright yoksa Node sürümü (bas.js) çalışır."""
import sys, os, subprocess
if len(sys.argv) != 3: sys.exit(__doc__)
d = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ, NODE_PATH=os.environ.get("NODE_PATH", "/opt/node-tools/node_modules"))
sys.exit(subprocess.call(["node", os.path.join(d, "bas.js"), sys.argv[1], sys.argv[2]], env=env))
