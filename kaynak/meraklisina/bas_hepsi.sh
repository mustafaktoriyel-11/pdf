#!/bin/bash
# kullanım: bas_hepsi.sh <kısa-ad> ; /tmp/tv altına PDF ve sayfa görüntüleri
cd "$(dirname "$0")/../.."; mkdir -p /tmp/tv
for k in konu-ozeti test; do python3 kaynak/bas.py kaynak/meraklisina/$1-$k.html /tmp/tv/$1-$k.pdf; pdfinfo /tmp/tv/$1-$k.pdf | grep Pages; pdftoppm -r 80 -png /tmp/tv/$1-$k.pdf /tmp/tv/$1-$k; done
convert /tmp/tv/$1-konu-ozeti-[1-3].png +append /tmp/tv/$1-A.png; convert /tmp/tv/$1-konu-ozeti-[45].png /tmp/tv/$1-test-1.png +append /tmp/tv/$1-B.png; convert /tmp/tv/$1-test-[234].png +append /tmp/tv/$1-C.png
