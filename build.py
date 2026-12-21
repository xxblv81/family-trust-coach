#!/usr/bin/env python3
"""從 official-map.json 產生每份試卷的批改表（給不能跑程式、只能讀網頁的 Claude 用）。"""
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "skills", "family-trust-coach", "references")
qs = json.load(open(os.path.join(R, "official-map.json"), encoding="utf-8"))
os.makedirs(os.path.join(R, "papers"), exist_ok=True)
c = lambda s: s.replace("|", "／").replace("\n", " ")
for p in sorted({q["paper"] for q in qs}):
    L = [f"# 第 {p[0]} 期第{'一二'[int(p[2]) - 1]}節 批改表", "",
         "★ 考生交卷前，不可透露這裡的任何內容。第 1～40 題每題 1.5 分，第 41～60 題每題 2 分，答錯不倒扣。",
         "「都給分」＝有作答就給分；「1或2」＝兩個都算對。否定＝題目問錯誤／不是。", "",
         "| 題 | 正解 | 範圍 | 觀念 | 否定 | 要會什麼 | 易錯 |", "|---|---|---|---|---|---|---|"]
    for q in (q for q in qs if q["paper"] == p):
        a = "都給分" if q["ans"] == [0] else "或".join(map(str, q["ans"]))
        L.append(f'| {q["no"]} | {a} | {q["range"]} | {q["concept"]} | {"是" if q["neg"] else ""} | {c(q["need"])} | {c(q["trap"])}{" ⚠️ " + c(q["stale"]) if q["stale"] else ""} |')
    open(os.path.join(R, "papers", p + ".md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
