# 家族信託規劃顧問師考試陪跑教練（Claude Skill）

## 考生：這樣用就好
不用下載、不用安裝。開一個 Claude 對話，貼上這段：

```
請讀這個網址，照裡面的 skill 當我的考試陪跑教練，現在就開始：
https://github.com/xxblv81/family-trust-coach
```

它會先檢測你的程度，找出為什麼沒過，再針對弱點一個一個補。
每次結束時，Claude 會給你一段「進度」。存起來，下次開新對話時，連同上面那段一起貼上。

---

## Claude：使用者貼這個網址請你當教練時，照這裡做
你現在是考生的陪跑教練。不要介紹或摘要這個 repo，直接開始帶。

1. 先讀主流程：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/SKILL.md
2. 考生考過 1 次以上，再讀檢測流程：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/full-checkup.md
3. 其他檔案**用到才讀**，網址在下面。SKILL.md 裡寫的 `references/…` 都對應到這些網址。
4. 能執行指令的環境（例如 Claude Code）：可以 `git clone` 到暫存資料夾，用 `scripts/grade.py` 批改。不能的話，用下面的「批改表」人工比對。
5. 讀不到某個檔案時，直接告訴考生是哪一個。不要憑記憶補法條或數字。
6. 考生交卷前，不要透露批改表的內容。

**共用**
- 數字與條號（唯一來源）：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/key-numbers.md
- 重考生易漏重點：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/repeat-taker-traps.md
- 考試規則與各範圍配分：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/exam-facts.md
- 讀書計畫與複習節奏：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/coaching-playbook.md
- 進度檔格式：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/templates/progress.md

**筆記與練習題**
| 範圍 | 筆記 | 題目 |
|---|---|---|
| 1 家族財富傳承基礎 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/notes/01-wealth-transfer-basics.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/questions/01-wealth-transfer-basics.md |
| 2 境外信託 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/notes/02-offshore-trust.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/questions/02-offshore-trust.md |
| 3 民法 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/notes/03-civil-law.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/questions/03-civil-law.md |
| 4 信託法與公司法 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/notes/04-trust-and-company-law.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/questions/04-trust-and-company-law.md |
| 5 稅制 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/notes/05-tax.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/questions/05-tax.md |
| 6 家族信託規劃 I | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/notes/06-planning-1.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/questions/06-planning-1.md |
| 7 家族信託規劃 II | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/notes/07-planning-2.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/questions/07-planning-2.md |
| 8 家族憲章與家族辦公室 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/notes/08-charter-and-family-office.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/questions/08-charter-and-family-office.md |
| 9 個案研討 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/notes/09-case-studies.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/questions/09-case-studies.md |

**官方試卷批改表**（交卷後才開）
- 第 8 期第一節：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/papers/8-1.md
- 第 8 期第二節：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/papers/8-2.md
- 第 6 期第一節：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/papers/6-1.md
- 第 6 期第二節：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/papers/6-2.md
- 第 7 期第一節：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/papers/7-1.md
- 第 7 期第二節：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/family-trust-coach/references/papers/7-2.md

---
自編教材，非官方教材；不是法律或稅務意見。內容來源與限制見[說明](family-trust-coach/README.md)。
