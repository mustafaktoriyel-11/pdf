#!/bin/sh
# commit + iki dala push. Kullanım: sh it.sh "mesaj"
cd /home/claude/pdf; export GIT_AUTHOR_NAME=Claude GIT_AUTHOR_EMAIL=noreply@anthropic.com GIT_COMMITTER_NAME=Claude GIT_COMMITTER_EMAIL=noreply@anthropic.com
git checkout -q -- araclar/__pycache__ 2>/dev/null
git fetch -q origin main:refs/remotes/origin/main; n=$(git log --oneline HEAD..origin/main | wc -l); [ "$n" = 0 ] || { echo "UZAKTA YENİ COMMIT VAR"; git log --oneline HEAD..origin/main; exit 1; }
git add -A . ':!**/__pycache__/*'; git commit -qm "$1"; git push origin HEAD:main 2>&1 | tail -1; git push origin HEAD:claude/baslik-guncelleme-1223 2>&1 | tail -1
