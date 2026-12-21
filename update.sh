#!/bin/bash
# 改完 skills/family-trust-coach/ 裡的檔案後執行：重建批改表、commit、推上 GitHub
# 用法：./update.sh "這次改了什麼"
set -euo pipefail
cd "$(dirname "$0")"
python3 build.py
git add -A
git commit -m "${1:-更新教材}"
git push
