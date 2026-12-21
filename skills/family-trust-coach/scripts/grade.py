#!/usr/bin/env python3
"""官方試卷批改與弱點分析（只用 Python 標準函式庫）

批改：  python3 grade.py grade 8-1 "3 1 3? 4 ..." --minutes 85 --out 進度資料夾
        答案照題號順序給 60 個；沒把握加 ?；沒寫填 0。也可以給檔案路徑。
總表：  python3 grade.py summary 進度資料夾
複測：  python3 grade.py retest "CFC" 進度資料夾     （找還沒寫過的同觀念官方題號）
比重：  python3 grade.py weight
單題批改：python3 grade.py check "6-1-50=2 7-1-49=3?" 進度資料夾
看考點： python3 grade.py show 8-1-02                  （考生作答後才可以用）
"""
import argparse, collections, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAP = os.path.join(HERE, "..", "references", "official-map.json")
RANGES = {1: "家族財富傳承基礎", 2: "境外信託實務", 3: "民法", 4: "信託法與公司法", 5: "稅制",
          6: "家族信託規劃 I", 7: "家族信託規劃 II", 8: "家族憲章與家辦", 9: "個案研討"}


def load():
    with open(MAP, encoding="utf-8") as f:
        return json.load(f)


def points(no):
    return 1.5 if no <= 40 else 2.0


def parse(raw):
    if len(raw) < 1000 and os.path.isfile(raw):
        with open(raw, encoding="utf-8") as f:
            raw = f.read()
    raw = raw.replace("？", "?").translate(str.maketrans("０１２３４", "01234"))
    raw = re.sub(r"\d+\s*[-~～–]\s*\d+\s*[:：]", " ", raw)          # 去掉「1-10：」這種標籤
    if re.search(r"\d+\s*[.、:：)]", raw):
        sys.exit("答案請不要寫題號，照順序給 60 個數字就好；可以用「1-10：」分段。")
    left = re.sub(r"[0-4]\s*\?|[0-4]|[\s,，;；|/]", "", raw)
    if left:
        sys.exit(f"看不懂這些字元：{left[:20]}（只能用 0～4 和 ?）")
    toks = re.findall(r"([0-4])\s*(\?)?", raw)
    if len(toks) != 60:
        sys.exit(f"需要 60 個答案，現在是 {len(toks)} 個。請核對有沒有漏題或多寫。")
    return [(int(a), bool(q)) for a, q in toks]


def grade(paper, raw, minutes):
    qs = [q for q in load() if q["paper"] == paper]
    if len(qs) != 60:
        sys.exit(f"沒有這份試卷：{paper}（可用 6-1 6-2 7-1 7-2 8-1 8-2）")
    rows = []
    for q, (a, unsure) in zip(qs, parse(raw)):
        ok = a != 0 and (q["ans"] == [0] or a in q["ans"])       # [0]＝凡作答一律給分
        rows.append({"id": q["id"], "a": a, "unsure": unsure, "ok": ok})
    return {"paper": paper, "minutes": minutes, "rows": rows}


def results(folder):
    out = []
    for p in sorted(glob.glob(os.path.join(folder, "檢測結果-*.json"))):
        with open(p, encoding="utf-8") as f:
            out.append(json.load(f))
    if not out:
        sys.exit("這個資料夾還沒有檢測結果。")
    return out


def checked(folder):
    p = os.path.join(folder, "複測紀錄.jsonl")
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def check(raw, folder):
    qmap = {q["id"]: q for q in load()}
    items = re.findall(r"([678]-[12]-\d{2})\s*=\s*([0-4])\s*(\?)?", raw.replace("？", "?"))
    if not items or len(items) != raw.count("="):
        sys.exit("格式：6-1-50=2 7-1-49=3?（題號＝期-節-兩位數題號）")
    if any(i not in qmap for i, _, _ in items):
        sys.exit("題號不存在，題號最後要兩位數，例如 7-1-05。")
    rows = []
    for i, a, u in items:
        q, a = qmap[i], int(a)
        ok = a != 0 and (q["ans"] == [0] or a in q["ans"])
        rows.append({"id": i, "a": a, "unsure": bool(u), "ok": ok, "concept": q["concept"]})
        print(f'- **{i}**［{q["concept"]}］{"對" if ok else "錯"}{"（沒把握，不算過）" if ok and u else ""}'
              + ("" if ok and not u else f'。要會：{q["need"]}'))
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "複測紀錄.jsonl"), "a", encoding="utf-8") as f:
            f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)


def table(title, head, rows):
    print(f"\n### {title}\n| " + " | ".join(head) + " |\n|" + "---|" * len(head))
    for r in rows:
        print("| " + " | ".join(str(x) for x in r) + " |")


def report(res):
    qmap = {q["id"]: q for q in load()}
    freq = collections.Counter(q["concept"] for q in qmap.values())
    rows = []
    for r in res:
        score = 0.0
        for x in r["rows"]:
            q = qmap[x["id"]]
            pt = points(q["no"])
            score += pt if x["ok"] else 0
            rows.append({**q, **x, "pt": pt})
        r["score"] = score
    table("分數", ["試卷", "分數", "用時（分）"],
          [[r["paper"], f'{r["score"]:g}', r["minutes"] or "—"] for r in res])
    by = {r["paper"]: r["score"] for r in res}
    for t in sorted({p[0] for p in by}):
        if f"{t}-1" in by and f"{t}-2" in by:
            avg = (by[f"{t}-1"] + by[f"{t}-2"]) / 2
            print(f"\n**第 {t} 期兩節平均 {avg:g} 分**，{'達到' if avg >= 70 else '未達'}合格線 70 分"
                  + ("" if avg >= 70 else f"，還差 {70 - avg:g} 分"))

    def group(key):
        g = collections.defaultdict(list)
        for x in rows:
            g[key(x)].append(x)
        return g

    def line(name, xs):
        ok = sum(x["ok"] for x in xs)
        return [name, f"{ok}/{len(xs)}", f"{ok / len(xs):.0%}", f'{sum(x["pt"] for x in xs if not x["ok"]):g}']

    table("各範圍（官方 9 大範圍）", ["範圍", "答對", "答對率", "失分"],
          [line(f"{k} {RANGES[k]}", v) for k, v in sorted(group(lambda x: x["range"]).items())])
    table("題型", ["題型", "答對", "答對率", "失分"],
          [line(k, v) for k, v in group(lambda x: x["type"]).items()]
          + [line("問「錯誤／不是」的題", v) if k else line("問「正確」的題", v)
             for k, v in sorted(group(lambda x: x["neg"]).items())]
          + [line("前 40 題（每題 1.5 分）" if k else "後 20 題（每題 2 分）", v)
             for k, v in sorted(group(lambda x: x["no"] <= 40).items(), reverse=True)])

    c = collections.Counter(("空白" if x["a"] == 0 else "沒把握" if x["unsure"] else "有把握", x["ok"]) for x in rows)
    table("把握度（找出「以為自己會」的地方）", ["狀況", "題數", "代表什麼"], [
        ["有把握、答錯", c["有把握", False], "觀念記錯了，最優先修"],
        ["沒把握、答錯", c["沒把握", False], "沒學過或沒記牢"],
        ["沒把握、答對", c["沒把握", True], "可能是猜中，不算會"],
        ["空白", c["空白", False], "答錯不倒扣，每題都要填"],
        ["有把握、答對", c["有把握", True], "真的會"]])

    cg = []
    for k, xs in group(lambda x: x["concept"]).items():
        lost = sum(x["pt"] for x in xs if not x["ok"])
        sure_wrong = sum(1 for x in xs if not x["ok"] and x["a"] and not x["unsure"])
        lucky = sum(1 for x in xs if x["ok"] and x["unsure"])
        if lost or lucky:
            cg.append((lost + 0.5 * sure_wrong + 0.5 * lucky, lost, k, xs, sure_wrong, lucky))
    cg.sort(key=lambda t: (-t[0], -freq[t[2]]))
    table("優先補強的觀念（失分多、記錯多的排前面）",
          ["順位", "觀念", "範圍", "答對", "失分", "有把握卻錯", "可能猜中", "近 3 期共考幾題"],
          [[i, k, xs[0]["range"], f'{sum(x["ok"] for x in xs)}/{len(xs)}', f"{lost:g}", sw, lk, freq[k]]
           for i, (_, lost, k, xs, sw, lk) in enumerate(cg[:12], 1)])
    wrong = [x for x in rows if not x["ok"] or x["unsure"]]
    if wrong:
        print("\n### 逐題處方（答錯或沒把握）")
        for x in sorted(wrong, key=lambda x: (x["concept"], x["id"])):
            tag = "沒把握但對" if x["ok"] else "空白" if not x["a"] else "沒把握且錯" if x["unsure"] else "有把握卻錯"
            ans = "都給分" if x["ans"] == [0] else "或".join(map(str, x["ans"]))
            print(f'- **{x["id"]}**［{x["concept"]}］{tag}：你答 {x["a"] or "—"}，正解 {ans}。要會：{x["need"]}'
                  + (f' 易錯：{x["trap"]}' if x["trap"] else "") + (f' ⚠️ {x["stale"]}' if x["stale"] else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("grade"); g.add_argument("paper"); g.add_argument("answers")
    g.add_argument("--minutes", type=int); g.add_argument("--out")
    s = sub.add_parser("summary"); s.add_argument("folder")
    r = sub.add_parser("retest"); r.add_argument("concept"); r.add_argument("folder", nargs="?")
    r.add_argument("--keep", default="7", help="留作總驗收的期別，不列出（預設第 7 期）")
    k = sub.add_parser("check"); k.add_argument("answers"); k.add_argument("folder", nargs="?")
    sub.add_parser("weight")
    w = sub.add_parser("show"); w.add_argument("id")
    a = ap.parse_args()
    if a.cmd == "grade":
        res = grade(a.paper, a.answers, a.minutes)
        if a.out:
            os.makedirs(a.out, exist_ok=True)
            n = 1
            while os.path.exists(p := os.path.join(a.out, f"檢測結果-{a.paper}-第{n}次.json")):
                n += 1                                             # 重做同一份不覆蓋舊紀錄
            res["attempt"] = n
            with open(p, "w", encoding="utf-8") as f:
                json.dump(res, f, ensure_ascii=False)
            print(f"已存：{p}")
        report([res])
    elif a.cmd == "summary":
        latest = {}
        for x in results(a.folder):
            if x["attempt"] > latest.get(x["paper"], {"attempt": 0})["attempt"]:
                latest[x["paper"]] = x                             # 同一份只看最近一次
        report([latest[k] for k in sorted(latest)])
    elif a.cmd == "retest":
        done = set()
        if a.folder and glob.glob(os.path.join(a.folder, "檢測結果-*.json")):
            done = {x["id"] for r_ in results(a.folder) for x in r_["rows"]}
        if a.folder:
            done |= {x["id"] for x in checked(a.folder)}
        hit = [q["id"] for q in load() if q["concept"] == a.concept and not q["paper"].startswith(a.keep)]
        if not any(q["concept"] == a.concept for q in load()):
            sys.exit("沒有這個觀念名稱，請用 weight 看清單。")
        print("還沒寫過：", "、".join(i for i in hit if i not in done) or "無")
        print("已寫過：", "、".join(i for i in hit if i in done) or "無")
    elif a.cmd == "check":
        check(a.answers, a.folder)
    elif a.cmd == "weight":
        qs = load()
        for key, name in (("range", "範圍"), ("concept", "觀念")):
            pts, n = collections.Counter(), collections.Counter()
            for q in qs:
                pts[q[key]] += points(q["no"]); n[q[key]] += 1
            table(f"近 3 期{name}比重", [name, "題數", "配分占比"],
                  [[f"{k} {RANGES[k]}" if key == "range" else k, n[k], f"{v / sum(pts.values()):.1%}"]
                   for k, v in pts.most_common()])
    else:
        print(json.dumps(next((q for q in load() if q["id"] == a.id), "沒有這題"), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
