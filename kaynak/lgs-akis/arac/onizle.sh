#!/bin/sh
ID=$1; cd /home/claude/pdf; mkdir -p /home/claude/is/$ID; rm -f /home/claude/is/$ID/s-*.png
python3 kaynak/bas.py kaynak/$ID/konu-ozeti.html kaynak/$ID/cikti.pdf || exit 1
NODE_PATH=${NODE_PATH:-/opt/node-tools/node_modules} node /home/claude/is/kontrol.js kaynak/$ID/konu-ozeti.html
pdfinfo kaynak/$ID/cikti.pdf | grep Pages
pdftoppm -r 75 -png kaynak/$ID/cikti.pdf /home/claude/is/$ID/s; ls /home/claude/is/$ID/
