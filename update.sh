#!/bin/bash
# 改完 family-trust-coach/ 裡的檔案後執行：重新打包 zip、commit、推上 GitHub
# 用法：./update.sh "這次改了什麼"
set -euo pipefail
cd "$(dirname "$0")"
rm -f family-trust-coach.zip
zip -rqX family-trust-coach.zip family-trust-coach -x "*.DS_Store"
git add -A
git commit -m "${1:-更新教材}"
git push
