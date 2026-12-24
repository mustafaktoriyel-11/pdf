#!/bin/sh
# Kullanım (depo kökünde): sh kaynak/lgs-akis/arac/onizle.sh <ID> [konu-ozeti|test]
ID=$1; AD=${2:-konu-ozeti}; O=/tmp/onizle/$ID; mkdir -p $O; rm -f $O/s-*.png
python3 kaynak/bas.py kaynak/$ID/$AD.html kaynak/$ID/cikti.pdf || exit 1
NODE_PATH=${NODE_PATH:-/opt/node-tools/node_modules} node kaynak/lgs-akis/arac/kontrol.js kaynak/$ID/$AD.html
pdfinfo kaynak/$ID/cikti.pdf | grep Pages
pdftoppm -r 75 -png kaynak/$ID/cikti.pdf $O/s; ls $O
